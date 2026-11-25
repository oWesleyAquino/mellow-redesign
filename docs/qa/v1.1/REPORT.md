# QA Mellow V1.1 — 25/11/2026

## Base e escopo
Base: ZIP V1.0 original. Produção V1.0 confirmada pelo usuário na Vercel; V1.1 não publicada. Foram consultadas as diretrizes fornecidas no projeto: Diretriz-base, Diretriz-de-exemplo-e-padrão, diretriz-divulgação, Design-System-SaaS e pasted.txt (Golden Circle). O diretório local Second Brain e a versão atual de suas outras skills não estão acessíveis. Preservados as 19 rotas, conteúdo, ativos/referências, paleta, tipografia e ausência de audiovisual. Não houve alteração do Git remoto.

## Correções
- Cards: separação estrutural de texto e arte, mantendo seta no topo direito; revisão dos cinco cards. Captura `communities-desktop.png`.
- Experience Lab: camada de saída inerte e removida, entrada lateral com fade/escala, stagger, transição de acento e suporte a reduced motion. Trocas rápidas cancelam animação anterior. Captura `experience-delivery.png`.
- FAQ: estado exclusivo, hover por mouse, toque com fechamento/alternância, Enter/Escape, aria-expanded/aria-hidden, painel inerte fechado e transição 350 ms. Capturas desktop/mobile.
- Formulários simulados: botão desabilitado no HTML até JS registrar o manipulador. Sem envio intencional de dados.
- Dependências: pin Next 15.5.29 e override PostCSS 8.5.23 conforme validação do usuário na V1.0. O lockfile do usuário não estava presente no ZIP original; preservar o arquivo local e sincronizar com npm install.

## Evidências executadas
| Verificação | Status | Evidência |
|---|---|---|
| 19 rotas, links internos, H1, módulos sincronizados, sem vídeo | Aprovado | check.log |
| 7 testes Node (inclui servidor HTTP, assets e 404, IDs/ARIA e formulários) | Aprovado | unit-http.log |
| Renderização Chromium 19 × 10 larguras (320,360,390,430,768,1024,1280,1440,1920,2560) | Aprovado, sem overflow horizontal global | browser-render.log |
| Menus, corrida, filtro/busca delivery, modal, cadastro, FAQ, simulador e carrossel | Aprovado nos cenários executados | browser-render.log e tests/browser-render.py |
| Cards sem colisão ícone/texto, FAQ desktop/touch/teclado, troca rápida de categorias, reduced motion | Aprovado | interactions.log e tests/v11-interactions.py |
| Erros JavaScript nos cenários Chromium | Nenhum capturado | browser-render.log |
| Revisão visual dirigida | Capturas das áreas corrigidas inspecionadas; não auditoria manual de cada página | PNGs neste diretório |
| HTTP no navegador | Bloqueado por política do navegador (ERR_BLOCKED_BY_ADMINISTRATOR); HTTP Node aprovado separadamente | testes |
| npm install, npm audit, Next build, TypeScript/Lint da V1.1 | Bloqueados: DNS do registry npm indisponível; executar localmente | comandos abaixo |
| Firefox, WebKit, dispositivos físicos | Não executado | pendente |
| Lighthouse, Core Web Vitals, axe-core, WCAG integral, leitor de tela | Não executado | pendente |
| Ativos e fontes oficiais, links externos e produção V1.1 | Não validados neste ambiente | pendente |

O Chromium recebeu HTML, CSS e JS diretamente, com ativos locais de fallback e sem fontes externas. Isso não comprova o comportamento HTTP de produção. As capturas antigas do ZIP estão em before/; não são capturas da produção. A V1.1 não deve ser declarada 100% validada antes dos testes pendentes.

## Reproduzir localmente (Windows)
1. Preservar `.git`, `package-lock.json` e arquivos locais não relacionados. Copiar conteúdo do ZIP para a pasta Mellow, substituir arquivos correspondentes; não apagar a pasta inteira.
2. `npm install`, `npm audit`, `npm run check`, `npm test`, `npm run build`.
3. `npm run preview` ou `npm run dev`; conferir as três áreas em navegador real, links e imagens.
4. Opcional, com Python disponível: `python -m pip install playwright`, `python -m playwright install chromium`, `python tests/browser-render.py`, `python tests/v11-interactions.py`. Se houver Chromium local, definir CHROMIUM_PATH. Executar a partir da raiz do projeto.
5. Lighthouse mobile e desktop em versão local/preview, axe ou equivalente, testes Firefox/WebKit e revisão manual de teclado, contraste, zoom e leitor de tela. Registrar resultados reais; não usar a nota Lighthouse como prova integral de WCAG.
6. Após aprovação, commit e push para main; confirmar Ready e acessar URL de produção.
