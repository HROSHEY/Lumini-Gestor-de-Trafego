# Imagem de base com o Gemini (opcional)

O Gemini gera a **imagem de fundo**. O texto (título, preço, botão) entra depois, em HTML, pelo `render.py`. Assim você tem arte completa sem letra errada.

## Como acessar
- **Assinatura do Gemini conectada ao agente**, se o seu agente permitir geração de imagens.
- **API do Gemini**: guarde a chave no cofre do agente (por exemplo `GEMINI_API_KEY`) e nunca a cole no chat.

## Como pedir a imagem
Inclua sempre:

1. **Proporção:** 1:1, 4:5 ou 9:16, conforme o formato.
2. **"Sem nenhum texto, letras, números, logotipos ou marcas d'água na imagem."**
3. **Espaço livre:** "deixe a metade inferior mais escura e limpa, para colocar texto por cima".
4. **Cena:** o que aparece (pessoa, objeto, ambiente), o estilo e a luz.
5. **Paleta:** as cores da marca da configuração.

## Modelo de pedido

> Imagem [1:1 / 4:5 / 9:16], estilo [fotográfico / ilustração], mostrando [cena]. Paleta em [cores]. Sem nenhum texto, letras, números, logotipos ou marcas d'água. Deixe a parte [inferior / central] mais limpa e escura, para eu colocar um título e um botão por cima. Composição que funcione em tela de celular.

## Depois de gerar
1. Confira se **não há texto** na imagem. Se houver, peça de novo.
2. Salve o arquivo e use `--var IMAGEM=caminho.png` no `render.py`.
3. Veja o resultado em tamanho de celular e em zoom.

## Direitos e segurança
- Não peça imagens de pessoas reais, marcas ou personagens de terceiros.
- Não envie ao Gemini dados de clientes nem prints com informações da conta.
