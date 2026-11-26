# Mellow — Redesign conceitual V1.1

Estudo independente de UX/UI, não contratado, aprovado ou operado pela Mellow. A proposta conecta mobilidade, delivery, comércio, eventos, comunidades, clube e parceiros em uma experiência institucional responsiva. Não há backend, cadastro real, pagamentos, audiovisual ou coleta de informações pessoais.

## Executar no VS Code

Requisito: Node.js 20 ou superior (preferencialmente LTS). Extraia o ZIP e abra a pasta `mellow-redesign` no VS Code. No terminal integrado:

```bash
npm run preview
```

Abra http://127.0.0.1:4173/ . Esse servidor Node usa a mesma composição de páginas, CSS e JS do projeto, sem instalar dependências. Encerre com Ctrl+C.

Para executar o Next.js com React e TypeScript:

```bash
npm install
npm run dev
```

Abra http://localhost:3000/ . Para produção:

```bash
npm run check
npm test
npm run build
```

A configuração de exportação estática do Next gera `out/`. Use Vercel com preset Next.js ou um servidor estático para `out/`. Não use `npm start` com export estático (o script foi omitido). A V1.0 está publicada em https://mellow-redesign.vercel.app/. A V1.1 é uma candidata local, ainda não publicada. Preserve o package-lock.json existente da sua instalação e execute npm install, npm audit, npm run check, npm test e npm run build.

## Escopo

19 rotas: `/`, `/sobre`, `/mobilidade`, `/delivery`, `/lojas`, `/eventos`, `/comunidades`, `/clube`, `/clube/founder`, `/parceiros`, `/parceiros/motoristas`, `/parceiros/entregadores`, `/parceiros/lojistas`, `/ajuda`, `/contato`, `/entrar`, `/cadastro`, `/privacidade`, `/termos`.

- Header sticky, menus desktop hover/clique/teclado, menu móvel por toque.
- Bento grid, fotografia/ilustração estática, motion CSS, cinco experiências de produto e navegação multipágina.
- Mapa ilustrativo, resumo de corrida, filtros, busca, detalhes em dialog, FAQ e formulários demonstrativos.
- Dados fictícios identificados; nenhum pedido, corrida ou cadastro é efetivamente enviado.
- Paleta laranja, grafite, off-white e lima; cores temáticas; Space Grotesk e Inter carregadas online com fallback local; tokens em `public/assets/site.css`.

## Arquitetura e decisões

Next.js 15, React 19 e TypeScript para shell e roteamento estático; funções de composição reutilizáveis em `src/lib/view.mjs`, dados em `data.mjs`, iconografia SVG própria em `icons.mjs`, interações em JS nativo e CSS. A opção de HTML compartilhado permite a prévia sem dependências, mas não equivale a uma biblioteca React idiomática de 39 componentes. Tailwind, Motion e Lucide não foram instalados: seus comportamentos relevantes foram implementados em CSS/JS/SVG. Carrossel manual de benefícios com controles e indicadores; sem autoplay.

Para alterar dados e composição, edite `src/lib/*.mjs` e sincronize a cópia de navegador em `public/assets/` (`node scripts/sync.mjs`). A CSS e o JS interativo ficam em `public/assets/`. O arquivo de design registra tokens, estados e critérios.

## Ativos e direitos

O ícone, a imagem urbana e as ilustrações são referenciados pelos endereços públicos da Mellow. Não foi possível baixar/verificar o logotipo completo. A marca textual é provisória, não uma proposta de novo logo. As ilustrações SVG locais são substituições conceituais, não fotografias. O uso público da marca e dos ativos exige avaliação de direitos. As páginas legais explicam a demonstração e apontam para as políticas oficiais; não substituem documentos legais da empresa. Não há contador de vagas inventado.

## V1.1 — refinamentos

- Cards de serviço: regiões de texto e arte separadas, sem sobreposição.
- Experience Lab: animação de saída e entrada da tela completa, cor contextual, stagger e proteção contra cliques sucessivos; movimento reduzido respeitado.
- FAQ: hover exclusivo com mouse, toque exclusivo em touch, teclado e Escape, transição animada e ARIA sincronizada.
- Formulários: botões de envio inicialmente desabilitados até o handler de simulação estar registrado.
- Next.js fixado em 15.5.29 e override PostCSS 8.5.23, reproduzindo a configuração validada pelo usuário na V1.0. Não inclui lockfile novo; preserve o local.

## QA

Veja `docs/qa/v1.1/REPORT.md` para evidências, escopo e bloqueios. `npm run check` e `npm test` passaram. Os testes de Chromium renderizaram o mesmo HTML/CSS/JS em 19 rotas × 10 larguras, com fontes de fallback e imagens locais. O HTTP foi testado separadamente no servidor preview. Não equivale a um E2E do Next publicado. O npm registry não estava acessível neste ambiente; instalação, build Next, auditoria npm e Lighthouse da V1.1 permanecem pendentes. Firefox, WebKit e WCAG integral não foram validados.

Repositório: https://github.com/oWesleyAquino/mellow-redesign


## QA final e execução independente · 2026-11-25

[Case, execução e checklist de publicação](docs/2026-11-25%20-%20Case%20e%20aprovacao.md).

Comando após build: `node scripts/aprovar-local.mjs`. URL: http://127.0.0.1:4306/ . Cada aplicação tem aprovação separada; os resultados de Chromium, Firefox e WebKit estão no relatório da Fase 03. WebKit não equivale a Safari real. Publicação permanece pendente.


## Versão aprovada para publicação · 2026-11-26

Aprovação visual individual informada pelo usuário na Fase 04. Identidade, funcionalidades e limitações demonstrativas preservadas. [Case e checklist](docs/2026-11-25%20-%20Case%20e%20aprovacao.md). Safari real, dispositivos físicos, leitores de tela, Core Web Vitals de campo e direitos/licenças continuam pendentes de conferência, sem declaração de aprovação automática. Screenshots locais da versão modernizada em `docs/case-fase04/`.

<!-- ENTREGA-FASE04 -->
## Entrega da Fase 04 · 2026-11-26

Código aprovado visualmente e validado localmente. Produção continua protegida; acesso público e smoke remoto pendentes da autorização específica de proteção Vercel. [Case atualizado, capturas e limites](docs/2026-11-26%20-%20Publicacao%20e%20evidencias.md). Os registros de pendência datados da Fase 03 abaixo/acima são históricos, anteriores ao aceite informado na Fase 04.
