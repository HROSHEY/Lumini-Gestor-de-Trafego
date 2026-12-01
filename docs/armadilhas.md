# Armadilhas reais de quem gerencia tráfego

Lições aprendidas operando campanhas de venda direta. Nenhuma depende de produto ou conta específicos.

## Medição

### A Meta mostra mais vendas do que o checkout
**Sintoma:** o gerenciador diz 10 compras e a plataforma de vendas tem 7.

**Causas comuns**
- **Compra duplicada no Pixel:** a plataforma de checkout envia o evento e **uma segunda fonte** (ferramenta de rastreamento, servidor próprio, integração antiga) envia o mesmo evento.
- **Valores levemente diferentes** nas duas fontes (por exemplo, com e sem a taxa), o que impede a Meta de juntar os eventos como um só.
- **Tipos de evento repetidos:** `omni_purchase`, `purchase` e `offsite_conversion.fb_pixel_purchase` descrevem a mesma compra. Somar tudo dá 3 vezes o real. O `insights.py` usa só um tipo.

**Como investigar**
1. Compare a quantidade e o valor de cada compra na Meta e na plataforma.
2. Veja de onde cada evento chega: a ferramenta de eventos do Pixel mostra a origem (navegador ou servidor).
3. Procure integrações que ainda enviam eventos à Meta, mesmo sem a conta conectada na tela principal.
4. Resolva **desligando uma das fontes**, não criando conversões novas por conta própria.

**Regra:** enquanto a duplicidade existir, decida pelo número da **plataforma de vendas**, não pelo da Meta.

### O preço do checkout não é o preço da página
Alguns checkouts somam uma taxa ao valor exibido. Confira o **preço final** antes de colocá-lo na arte, para a promessa do anúncio bater com o que o cliente paga.

### Janela de atribuição e fuso
Dois períodos só são comparáveis se usarem a mesma janela de atribuição e o mesmo fuso horário. A diferença entre Meta e checkout muitas vezes está aqui.

### Dia em andamento
Os números mudam ao longo do dia. Marque como parcial e informe o horário da coleta.

## Campanha

### Mudar muito atrapalha a leitura
Trocar orçamento duas vezes, trocar a arte e ligar e desligar anúncios no mesmo período impede de saber o que causou o resultado. **Uma mudança por vez** e espere o intervalo mínimo da configuração.

### Anúncio apontando para a página errada
Depois de várias trocas, um anúncio pode ficar com a arte de um preço e a página de outro. Isso queima verba sem venda. **Confira o link e a promessa de cada anúncio** quando o resultado piorar sem motivo claro.

### Dois preços disputando a mesma verba
Testes de preço no mesmo conjunto dividem o orçamento e ficam sem amostra. Teste um por vez ou separe a verba.

### Não restrinja com amostra pequena
Com poucas vendas, não corte público, posicionamento nem horário. Um posicionamento sem venda com pouco gasto não prova nada.

## Publicação

### Reprovação da Meta
Leia o motivo. Se for algo claro (texto, imagem, promessa), corrija **uma vez** e reenvie. Se reprovar de novo, **pare**. Trocar palavras só para driblar o filtro, disfarçar o conteúdo ou criar contas e páginas novas aumenta o risco de restrição na conta inteira.

### Duplicar sem necessidade
Criar o mesmo anúncio várias vezes confunde a medição e pode gerar bloqueio. Leia o que já existe antes de criar.

### Criar ativo
Um anúncio criado ativo começa a gastar antes de ser conferido. Crie **pausado**, leia de volta e só então ative.

### Mexer no campeão
O campeão é o que paga as outras tentativas. Duplique e teste ao lado, sem editá-lo.

### Autonomia sem limites
Um agente que age sozinho precisa de **limites escritos**: teto de gasto, máximo de anúncios por dia, o que pode e o que não pode fazer. Sem eles, volte para o nível em que você aprova. E configure um limite de gasto na própria conta de anúncios.

### Link sem UTM
Sem o nome do anúncio em `utm_content`, não dá para ligar cada venda ao anúncio que a gerou. O `preparar.py` monta o link certo.

## Criativo

### Texto borrado ou com letra errada
Modelos de imagem erram acento e número. Use a imagem só como fundo, sem texto, e escreva o texto em HTML (o `render.py` faz isso).

### Arte cortada no celular
Respeite as áreas seguras (no 9x16, 250 px livres no topo e 340 px embaixo) e confira a arte no tamanho de um celular.

### Promessa do anúncio diferente da página
Se o anúncio fala de um canal ou preço que a página não repete, a conversão cai. Alinhe antes de criar novas artes.

## Segurança

- Token **só no cofre ou em variável de ambiente**, nunca na URL, no chat nem em arquivo.
- Para consultas do dia a dia, use um usuário do sistema com permissão **só de leitura**.
- Se o agente pedir o token no chat, recuse.
- Defina um **limite de gasto na própria conta de anúncios**: é uma proteção que não depende do agente.
