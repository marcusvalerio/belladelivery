# Bella Delivery

Site de pedidos (modelo Nonna) + painel de gestão + app do entregador, num só projeto.

- `public/index.html`: site do cliente (cardápio, sacola, endereço com área de entrega, cupom, acompanhamento do pedido)
- `public/admin.html`: painel da equipe em `/painel` (pedidos, cozinha, PDV, cardápio, estoque, entregas, área de entrega, caixa, clientes e cupons, relatórios, app do entregador, configurações)
- `api/`: funções da Vercel que falam com o banco Neon (Postgres)
- `prototipos/`: protótipos originais

Variáveis de ambiente: `DATABASE_URL` (Neon) e `APP_SECRET` (assinatura do login).
Primeiro acesso ao painel: Bella, PIN 1234. Troque os PINs em Configurações › Equipe.

## Vários restaurantes

- `/admin/central`: admin central (senha na variável `CENTRAL_PASSWORD`). Cadastra restaurantes, cria e redefine o login do dono (e-mail e senha), gera PIN novo para a equipe, pausa ou desativa a loja e mostra a saúde do sistema (banco, variáveis, pedidos parados, lojas sem login do dono).
- Login: o dono entra com e-mail e senha (guardada com scrypt na chave `owner`); a equipe entra com PIN.
- `/<loja>`: site do restaurante · `/<loja>/painel`: painel. Sem loja na URL (`/`, `/admin`) = loja `bella`.
- No banco, `kv` e `orders` têm a coluna `tenant`; a tabela `tenants` lista os restaurantes.
- Loja nova começa **pausada**, com cardápio de exemplo e só o usuário dono.

## Design (dez/2026)

Site, painel, app do entregador e central seguem a diretriz Bella: vinho noite, tomate só em ação, gelo em recados, Hanken Grotesk + Inter, ponto tomate nos títulos.
- `diretriz/`: manual, ícones, logo, aplicações e apresentação do branding book
- `app/`: protótipo navegável do app do cliente (dados de exemplo)
- `admin-selos/`: gerador de selos, posts e textos para o Instagram
- `ferramentas/design/`: scripts que aplicaram o design novo em `public/`
