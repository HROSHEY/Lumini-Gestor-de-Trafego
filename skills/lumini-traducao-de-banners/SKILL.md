---
name: lumini-traducao-de-banners
description: Traduz ou refaz o texto de banners, topos de checkout e artes parecidas a partir de um molde HTML, com letras nítidas e nas dimensões exatas. Use quando a pessoa pedir "traduz esse banner", "refaz o banner do checkout", "troca o preço do banner", "as letras ficaram borradas" ou "adapta essa arte para o espanhol".
---

# Tradução e edição de banners

Nunca edite o texto direto sobre um PNG ou JPG pronto. Reconstrua em HTML e renderize.

Recursos ao lado deste arquivo: `scripts/render.py`, `assets/banner-checkout.html` e `referencias/idiomas.md`.

## Procedimento

1. **Localizar ou criar o molde HTML.**
   - Procure no workspace o HTML original do banner. Se não existir, parta de `assets/banner-checkout.html` ou reconstrua o layout em HTML/CSS reproduzindo cores, ícones, fontes, espaçamentos e proporções da arte de referência.
   - **Regra:** nunca apague com pincel, faça inpainting nem sobreponha texto sobre uma imagem rasterizada pronta. Isso deixa resíduo e borra as palavras.
2. **Atualizar o texto e ajustar o layout.**
   - Edite o texto direto no HTML, revisando ortografia e acentuação do idioma de destino (veja `referencias/idiomas.md`).
   - Reserve folga: ao traduzir, o texto costuma ficar mais longo. Ajuste fontes, quebras de linha e espaçamentos no CSS para evitar cortes e sobreposições.
   - Ao mudar de país, ajuste **moeda e formato do preço** (veja `referencias/idiomas.md`).
   - Salve o molde atualizado junto aos ativos do projeto, para editar depois.
3. **Renderizar nas dimensões exatas.**

   ```bash
   python3 -I scripts/render.py --html assets/banner-checkout.html --dimensoes 1200x360 --saida banner-es.png \
     --var TITULO="..." --var SUBTITULO="..." --var ITEM_1="..." --var ITEM_2="..." --var ITEM_3="..."
   ```

   - **Regra:** exporte sempre em PNG, nas dimensões que a plataforma exige (por exemplo 1200×360 para topo de checkout). Use `--escala 2` quando precisar de mais nitidez em telas de alta densidade. O script confere as dimensões do PNG ao final.
   - Os marcadores aceitam valor padrão. Veja o comentário no topo do modelo.
4. **Inspecionar visualmente o arquivo.**
   - Abra e leia o PNG com a ferramenta de leitura de imagem antes de responder.
   - **Regra:** nunca entregue sem conferir cada palavra, selo, número e ícone. Falha de fonte, corte de caixa ou baixa resolução não aparecem olhando só o código.

## Formato de entrega e verificação

### Como verificar antes de entregar
- **Nitidez:** palavras, selos, números e ícones legíveis, com bordas limpas.
- **Fidelidade e idioma:** texto completo, sem erro de digitação, sem mistura involuntária de idiomas e com acentos e sinais certos (¿ ¡ ñ).
- **Preço:** moeda e formato do país de destino, igual ao do checkout.
- **Dimensões:** o PNG tem os pixels exatos da plataforma de destino.
- **Celular:** a arte continua legível em tela pequena.

### Como entregar
- O link do PNG final e o do molde HTML salvo.
- As dimensões geradas e os termos traduzidos ou corrigidos.
- Não suba nem altere nada em plataformas externas (checkouts, gerenciadores) sem pedido explícito. Ofereça o upload como próximo passo.
