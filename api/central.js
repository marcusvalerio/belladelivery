import crypto from "node:crypto";
import { sql, send, readBody, sign, auth, kvSet, kvGet, hashPass, checkPass, isEmail, q } from "./_lib.js";
import { DEFAULTS } from "./_defaults.js";
// Admin central: cria e gerencia restaurantes.
// POST {action:"login", senha} | GET (lista) | GET ?health=1 | GET ?loja=slug (detalhe)
// POST {action:"create"|"toggle"|"owner"|"ownerReset"|"teamPin"|"pause"|"delete", ...}
const SENHA = process.env.CENTRAL_PASSWORD || "12345678910"; // provisória: troca obrigatória no primeiro acesso
const TEMP = "12345678910";
function ok(a, b) { const x = Buffer.from(String(a)), y = Buffer.from(String(b)); return x.length === y.length && crypto.timingSafeEqual(x, y); }
export default async function handler(req, res) {
  try {
    const b = req.method === "POST" ? await readBody(req) : {};
    if (b.action === "login") {
      await new Promise(r => setTimeout(r, 400));
      const st = await kvGet("_sys", "central");
      if (st) { if (!checkPass(b.senha || "", st.hash)) return send(res, 401, { error: "Senha incorreta" }); return send(res, 200, { token: sign({ central: true }) }); }
      if (!ok(b.senha || "", SENHA)) return send(res, 401, { error: "Senha incorreta" });
      return send(res, 200, { token: sign({ central: true, temp: true }), mustChange: true });
    }
    const a = auth(req); if (!a || !a.central) return send(res, 401, { error: "auth" });
    if (b.action === "setpass") {
      const n = String(b.senha || "");
      if (n.length < 10) return send(res, 400, { error: "A senha nova precisa ter pelo menos 10 caracteres." });
      if (n === TEMP || n === SENHA) return send(res, 400, { error: "Escolha uma senha diferente da provisória." });
      await kvSet("_sys", "central", { hash: hashPass(n), at: new Date().toISOString() });
      return send(res, 200, { ok: true, token: sign({ central: true }) });
    }
    if (a.temp) return send(res, 403, { error: "troca", mustChange: true });

    if (req.method === "GET" && q(req, "health")) {
      const t0 = Date.now(); let db = true, dbErr = "";
      try { await sql`select 1`; } catch (e) { db = false; dbErr = String(e.message || e); }
      const ms = Date.now() - t0;
      const checks = [
        { k: "Banco de dados", ok: db, info: db ? `respondeu em ${ms} ms` : dbErr },
        { k: "Segredo dos tokens (APP_SECRET)", ok: !!process.env.APP_SECRET && process.env.APP_SECRET !== "dev-secret-troque", info: process.env.APP_SECRET ? "configurado" : "usando o valor padrão: configure na Vercel" },
        { k: "Senha da central", ok: !!(await kvGet("_sys", "central").catch(() => null)), info: (await kvGet("_sys", "central").catch(() => null)) ? "senha própria definida" : "ainda é a provisória: troque já" },
      ];
      let stuck = [], noOwner = [], counts = {};
      if (db) {
        stuck = await sql`select tenant, num, status, extract(epoch from now()-updated_at)::int as idle from orders
          where status in ('novo','aceito','preparo','pronto','rota') and updated_at < now() - interval '45 minutes' order by updated_at limit 30`;
        noOwner = (await sql`select t.slug, t.name from tenants t where t.active and not exists (select 1 from kv where kv.tenant=t.slug and kv.key='owner')`);
        counts = (await sql`select (select count(*)::int from tenants) as lojas, (select count(*)::int from orders) as pedidos,
          (select count(*)::int from orders where created_at > now() - interval '1 hour') as hora,
          (select pg_size_pretty(pg_database_size(current_database()))) as tamanho`)[0];
      }
      return send(res, 200, { checks, stuck, noOwner, counts, at: new Date().toISOString(), region: process.env.VERCEL_REGION || "local" });
    }
    if (req.method === "GET" && q(req, "loja")) {
      const slug = String(q(req, "loja")).toLowerCase();
      const users = (await kvGet(slug, "users")) || [], owner = await kvGet(slug, "owner"), paused = await kvGet(slug, "paused");
      return send(res, 200, { team: users.map(u => ({ id: u.id, name: u.name, role: u.role })), owner: owner ? { email: owner.email } : null, paused: !!paused });
    }
    if (req.method === "GET") {
      const rows = await sql`
        select t.slug, t.name, t.active, t.owner, t.phone, t.created_at,
          (select count(*)::int from orders o where o.tenant=t.slug and o.created_at > now() - interval '1 day') as hoje,
          (select count(*)::int from orders o where o.tenant=t.slug and o.created_at > now() - interval '30 days') as mes,
          (select coalesce(sum((data->>'sub')::int - coalesce((data->>'desc')::int,0) + coalesce((data->>'fee')::int,0)),0)::bigint
             from orders o where o.tenant=t.slug and o.status <> 'cancelado' and o.created_at > now() - interval '30 days') as fat_mes,
          (select max(created_at) from orders o where o.tenant=t.slug) as ultimo
        from tenants t order by t.created_at`;
      return send(res, 200, rows);
    }
    if (req.method !== "POST") return send(res, 405, { error: "método" });

    const slug = String(b.slug || "").trim().toLowerCase();
    if (b.action === "create") {
      const name = String(b.name || "").trim().slice(0, 60), owner = String(b.owner || "").trim().slice(0, 40);
      const phone = String(b.phone || "").replace(/[^\d() +-]/g, "").slice(0, 20);
      const email = String(b.email || "").trim().toLowerCase(), senha = String(b.senha || "");
      if (!/^[a-z0-9-]{2,40}$/.test(slug) || ["api","admin","central","img","painel","prototipos"].includes(slug))
        return send(res, 400, { error: "Endereço inválido: use letras minúsculas, números e hífen." });
      if (!name || !owner) return send(res, 400, { error: "Informe o nome do restaurante e do dono." });
      if (!isEmail(email)) return send(res, 400, { error: "E-mail do dono inválido." });
      if (senha.length < 8) return send(res, 400, { error: "A senha do dono precisa ter pelo menos 8 caracteres." });
      const ex = await sql`select 1 from tenants where slug=${slug}`;
      if (ex[0]) return send(res, 409, { error: "Esse endereço já está em uso." });
      await sql`insert into tenants(slug,name,owner,phone) values(${slug}, ${name}, ${owner}, ${phone})`;
      const seed = { ...DEFAULTS,
        store: { ...DEFAULTS.store, name, addr: "Endereço não configurado: ajuste em Configurações › Loja" },
        users: [{ id: "u1", name: owner, role: "dono", pin: String(Math.floor(1000 + Math.random() * 9000)) }],
        riders: [], coupons: [], caixa: { open: false }, paused: true,
        cats: [], products: [], stock: [], zones: [], holidays: [],
        hours: [0,1,2,3,4,5,6].map(() => ({ on: false, a: "11:00", b: "23:00" })) };
      for (const [k, v] of Object.entries(seed)) await kvSet(slug, k, v);
      await kvSet(slug, "owner", { id: "u1", email, hash: hashPass(senha), mustChange: true });
      return send(res, 200, { ok: true });
    }
    const T = (await sql`select slug from tenants where slug=${slug}`)[0];
    if (!T) return send(res, 404, { error: "Restaurante não encontrado" });
    if (b.action === "delete") {
      if (slug === "bella") return send(res, 400, { error: "A loja principal não pode ser excluída." });
      if (String(b.confirm || "") !== slug) return send(res, 400, { error: "Confirmação não confere." });
      await sql`delete from orders where tenant=${slug}`; await sql`delete from kv where tenant=${slug}`; await sql`delete from tenants where slug=${slug}`;
      return send(res, 200, { ok: true });
    }
    if (b.action === "toggle") { await sql`update tenants set active=${!!b.active} where slug=${slug}`; return send(res, 200, { ok: true }); }
    if (b.action === "owner") { // cria ou redefine o login do dono
      const email = String(b.email || "").trim().toLowerCase(), senha = String(b.senha || "");
      if (!isEmail(email)) return send(res, 400, { error: "E-mail inválido." });
      if (senha.length < 8) return send(res, 400, { error: "A senha precisa ter pelo menos 8 caracteres." });
      const users = (await kvGet(slug, "users")) || [];
      let u = users.find(x => x.role === "dono");
      if (!u) { u = { id: "u" + Date.now().toString(36), name: String(b.name || "Dono").slice(0, 40), role: "dono", pin: String(Math.floor(1000 + Math.random() * 9000)) }; users.push(u); await kvSet(slug, "users", users); }
      await kvSet(slug, "owner", { id: u.id, email, hash: hashPass(senha), mustChange: true });
      return send(res, 200, { ok: true });
    }
    if (b.action === "teamPin") {
      if (!/^\d{4}$/.test(String(b.pin || ""))) return send(res, 400, { error: "O PIN precisa ter 4 números." });
      const users = (await kvGet(slug, "users")) || [];
      const u = users.find(x => x.id === b.id && x.role !== "dono");
      if (!u) return send(res, 404, { error: "Funcionário não encontrado" });
      u.pin = String(b.pin); await kvSet(slug, "users", users);
      return send(res, 200, { ok: true });
    }
    if (b.action === "pause") { await kvSet(slug, "paused", !!b.paused); return send(res, 200, { ok: true }); }
    send(res, 400, { error: "ação" });
  } catch (e) { send(res, 500, { error: String(e.message || e) }); }
}
