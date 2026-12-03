import { send, readBody, sign, auth, ensureSeed, kvGet, kvSet, q, ctx, hashPass, checkPass } from "./_lib.js";
// Dono entra com e-mail e senha (chave "owner", nunca enviada ao navegador).
// Equipe (atendente, cozinha, entregador) entra com PIN.
// GET  /api/login            -> equipe (sem o dono) + se a conta do dono já existe
// GET  /api/login?me=1       -> quem está logado
// POST {id,pin}              -> login da equipe
// POST {email,senha}         -> login do dono
// POST {setup:1,pin,email,senha}            -> cria a conta do dono (primeira vez, prova com o PIN antigo)
// POST {troca:1,atual,email,senha} + token  -> dono troca e-mail/senha
const hash = hashPass, check = checkPass;
const mail = e => String(e || "").trim().toLowerCase();
const okPass = s => typeof s === "string" && s.length >= 8;
const slow = () => new Promise(r => setTimeout(r, 300));

export default async function handler(req, res) {
  try {
    const c = await ctx(req, res, false); if (!c) return; const { t, T } = c;
    await ensureSeed(t);
    const users = (await kvGet(t, "users")) || [];
    const owner = await kvGet(t, "owner");
    const dono = users.find(u => u.role === "dono");
    const out = u => ({ token: sign({ t, id: u.id, role: u.role }), user: { id: u.id, name: u.name, role: u.role }, loja: T.name });
    if (req.method === "GET") {
      if (q(req, "me")) { const a = auth(req); const u = a && (a.t || "bella") === t && users.find(x => x.id === a.id); return u ? send(res, 200, { id: u.id, role: u.role, mustChange: u.role === "dono" && !!(owner && owner.mustChange) }) : send(res, 401, { error: "auth" }); }
      return send(res, 200, { team: users.filter(u => u.role !== "dono").map(u => ({ id: u.id, name: u.name, role: u.role })), owner: !!owner });
    }
    if (req.method !== "POST") return send(res, 405, { error: "método" });
    const b = await readBody(req);
    if (b.setup) {
      await slow();
      if (owner) return send(res, 409, { error: "A conta do dono já existe. Entre com e-mail e senha." });
      if (!dono || String(dono.pin) !== String(b.pin)) return send(res, 401, { error: "PIN do dono incorreto" });
      if (!/^\S+@\S+\.\S+$/.test(mail(b.email))) return send(res, 400, { error: "E-mail inválido" });
      if (!okPass(b.senha)) return send(res, 400, { error: "A senha precisa ter pelo menos 8 caracteres" });
      await kvSet(t, "owner", { id: dono.id, email: mail(b.email), hash: hash(b.senha) });
      return send(res, 200, out(dono));
    }
    if (b.troca) {
      const a = auth(req); if (!a || a.role !== "dono" || (a.t || "bella") !== t || !owner) return send(res, 401, { error: "auth" });
      await slow();
      if (!check(b.atual, owner.hash)) return send(res, 401, { error: "Senha atual incorreta" });
      const n = { ...owner };
      if (b.email) { if (!/^\S+@\S+\.\S+$/.test(mail(b.email))) return send(res, 400, { error: "E-mail inválido" }); n.email = mail(b.email); }
      if (b.senha) { if (!okPass(b.senha)) return send(res, 400, { error: "A senha precisa ter pelo menos 8 caracteres" }); if (check(b.senha, owner.hash)) return send(res, 400, { error: "Escolha uma senha diferente da atual" }); n.hash = hash(b.senha); delete n.mustChange; }
      else if (owner.mustChange) return send(res, 400, { error: "Crie uma senha nova para continuar" });
      await kvSet(t, "owner", n);
      return send(res, 200, { ok: true, email: n.email, token: sign({ t, id: a.id, role: a.role }) });
    }
    if (b.email !== undefined) {
      await slow();
      const u = owner && users.find(x => x.id === owner.id);
      if (!u || mail(b.email) !== owner.email || !check(b.senha, owner.hash)) return send(res, 401, { error: "E-mail ou senha incorretos" });
      return send(res, 200, { ...out(u), ...(owner.mustChange ? { token: sign({ t, id: u.id, role: u.role, temp: true }), mustChange: true } : {}) });
    }
    const u = users.find(x => x.id === b.id);
    await slow();
    if (!u || u.role === "dono" || String(u.pin) !== String(b.pin)) return send(res, 401, { error: "PIN incorreto" });
    return send(res, 200, out(u));
  } catch (e) { send(res, 500, { error: String(e.message || e) }); }
}
