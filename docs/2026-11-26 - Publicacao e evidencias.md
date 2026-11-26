---
tipo: case-publicacao
data: 2026-11-26
status: local-validado-producao-protegida
---
# Mellow — Publicação e evidências

Aprovação visual informada pelo usuário na Fase 04. Direção: Cidade e serviços reconhecíveis por cor e iconografia.

## Experiência implementada

Navegação contextual entre cinco serviços, indicação da página atual, ilustração com geometria assimétrica e reveal próprio; continuidade sem transição nativa instável.

## Estado observado

- Commit de código validado: `e7bd60b39d0ee756a4d2786eb5ce86c912690bef`.
- Branch de produção configurada: `main`; histórico e branch local de modernização preservados.
- Produção permanece com autenticação Vercel. Build protegido pronto; acesso público e smoke remoto não declarados concluídos. Autorização específica de mudança de proteção pendente.
- Deployment preparado: `dpl_LGidZWkbdHEiPPpVHpkc3YMk4Few`.
- Smoke local: 19 rota(s), sem achados axe, imagens quebradas, erros HTTP da origem ou exceções de página no escopo executado.
- Reflow na primeira rota: 390, 768, 1024 e 1440 px. As quatro larguras não foram executadas em todas as rotas por esse smoke.
- Três cenários de interação: desktop normal, mobile normal e mobile com movimento reduzido; cenário de jornada composto. Testes desta fase em Chromium/Chrome. Resultados anteriores em Firefox/WebKit permanecem históricos; WebKit não equivale a Safari real.
- Métricas exploratórias sem throttling não são Core Web Vitals de campo.

## Capturas

![Mellow — local-fase04, 390 px](case-fase04/local-fase04-390.png)

![Mellow — local-fase04, 1440 px](case-fase04/local-fase04-1440.png)

## Execução independente

Consultar o comando do README e o script local existente. No Second Brain, também é possível usar:

```powershell
node "C:/Users/weles.AVELL_W/Documents/Second Brain/Dev/Referências/QA-Fase03/iniciar.mjs" mellow
```

URL local: http://127.0.0.1:4306/mobilidade . Next exige dependências e build.

## Limites e pendências

Redesign conceitual independente. Navegação usa links normais; funções de serviço continuam simuladas.

Safari real, dispositivos físicos, leitores de tela, métricas reais de usuários e direitos/licenças de ativos permanecem pendentes. Os testes não certificam conformidade completa ou operação comercial real.

## Rollback

Conferir o commit anterior e o deployment anterior READY no relatório consolidado da Fase 04. Usar rollback apenas no projeto/equipe conferidos e validar novamente a URL. Reverter código com commit, sem force push. Não há garantia de rollback instantâneo onde não existia produção anterior READY.

Fonte: pedido do usuário, código e ensaios registrados em 26/11/2026; síntese do Codex. Evidências completas, vídeos e tentativas anteriores permanecem no Second Brain, no painel local da Fase 04.
