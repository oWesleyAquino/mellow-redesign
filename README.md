# Mellow — Redesign conceitual V1.0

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

A configuração de exportação estática do Next gera `out/`. Use Vercel com preset Next.js ou um servidor estático para `out/`. Não use `npm start` com export estático (o script foi omitido). Não há deploy realizado. A instalação de dependências e o build Next ainda precisam ser realizados em uma rede funcional.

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

## QA

`npm run check`: estrutura, 19 rotas, links internos, H1, consistência dos módulos e ausência de vídeo. `npm test`: quatro testes automatizados. O Chromium renderizou a composição HTML/CSS/JS em 1440, 768, 390 e 320 px (76 combinações), sem overflow horizontal; foram testados menus, filtros, busca, diálogo, FAQ, simulador e formulário. As restrições do navegador impediram navegar por HTTP local; o teste carregou diretamente o mesmo HTML/CSS/JS em Chromium, substituindo imagens externas por SVG local e usando fontes de fallback. Não equivale a um teste HTTP end-to-end do Next. Métricas Lighthouse/Core Web Vitals e WCAG AA completo ainda não validados. Veja `docs/qa.md` e capturas em `docs/screenshots/`.
