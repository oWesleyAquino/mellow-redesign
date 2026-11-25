# QA — V1.0

- PASS: `node scripts/check.mjs` (19 rotas únicas, referências internas, H1 único, ausência de vídeo, módulos sincronizados).
- PASS: `node --test tests/*.test.mjs` (4 testes).
- PASS: Chromium, HTML/CSS/JS renderizados diretamente, em 1440, 768, 390, 320 px (19 rotas por largura, 76 combinações, sem overflow horizontal).
- PASS: menu desktop hover, menu móvel toque e Escape; resumo de corrida; filtro Pizza e busca sem resultado; abertura e confirmação de modal e Escape; cadastro simulado; pesquisa FAQ e expansão; seleção de opção no simulador. Nenhum erro JavaScript de página capturado.
- BLOCKED: acesso HTTP local no navegador de testes, download de dependências npm e de ativos oficiais. O teste injetou os mesmos módulos e CSS no Chromium, usando imagens locais; as screenshots mostram o fallback de fontes e ativos. Não foi testado `next build` nem deploy. O arquivo `package-lock.json` será criado no primeiro `npm install` em ambiente com internet.
- PENDING: Lighthouse, métricas LCP/CLS/INP, auditoria WCAG completa, testes HTTP end-to-end, verificação das fontes/ativos originais, refinamento visual após feedback.
