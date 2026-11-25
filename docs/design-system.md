# Design system Mellow V1.1

Identidade validada: Urban Tech + Minimal Tech + Lifestyle; preservar logotipo original; sem audiovisual; manter motion de interface.

## Foundations
- Brand primary #F26419; accent #B9F26B; background #F4F1E9; foreground #171B1B; surface #FFFFFF; muted #626B65; border #DADDD4; surface-dark #292F2D.
- Semantic: success #18794E; warning #946200; error #C62828; info #2563EB. Texto laranja escuro #B6460F para contraste em superfície clara.
- Service accents: mobilidade #F26419, delivery #FFCC66, lojas #B9F26B, eventos #C2ADFA, comunidades #A8D9F0.
- Heading: Space Grotesk; body: Inter; fallback Arial; escala fluida clamp().
- Espaçamento 4/8/12/16/24/32/48/64/80/96/128; max width 1440; radius 12–32, pill para ações.
- Layout: grid responsivo, bento desktop, reordenação mobile. Breakpoints implementados: 520, 850, 1100 px, com medidas fluidas.

## Motion
Hover 200–350ms; reveal 550ms; menus 200ms; transição entre documentos via View Transition API quando suportada. Reduced motion respeitado. Sem vídeo e sem scroll hijacking.

## Componentes
Header, dropdown, menu móvel, breadcrumb, footer, botão, card de serviço, card de parceiro, hero, seção editorial, CTA, tabs, carrossel manual, FAQ, campos e selects, checkbox, busca, filtros, dialog, estados de resultado e vazio, mockup, mapa, seletor e benefício. Estados interativos incluem hover/focus/active, seleção, expansão, sucesso e validação nativa. Nem todos os 39 componentes planejados foram implementados como componentes React individuais.

## Refinamentos V1.1
Cards com três regiões (cabeçalho, arte, conteúdo); FAQ single-open com 350 ms e distinção mouse/toque; Experience Lab com transições de aproximadamente 590 ms, camada anterior inerte e cor temática.
