# Lumini Gestor de Tráfego

> Três skills para um agente de IA trabalhar como gestor de tráfego da Meta Ads: **lê os números sem mexer na conta**, **cria variações de anúncio a partir do campeão** e **traduz ou refaz banners com texto nítido**.

**Para:** OpenBot, Claude Code e qualquer agente que aceite skills ou instruções personalizadas · **Idioma:** português

> ### 🔔 O pedágio é um só
>
> Este material é **100% gratuito**, e eu não cobro nada por ele. Em troca, peço só uma coisa:
>
> **👉 Siga [@lumina_company](https://www.instagram.com/lumina_company/) no Instagram.**
>
> Lá eu compartilho mais skills, agentes e estratégias de venda online.

---

## Sumário

- [Recomendo usar com o OpenBot](#recomendo-usar-com-o-openbot)
- [O que tem aqui](#o-que-tem-aqui)
- [Como as skills trabalham juntas](#como-as-skills-trabalham-juntas)
- [Regras de segurança embutidas](#regras-de-segurança-embutidas)
- [Requisitos](#requisitos)
- [Passo 1: criar o token da Meta (somente leitura)](#passo-1-criar-o-token-da-meta-somente-leitura)
- [Passo 2: guardar o token com segurança](#passo-2-guardar-o-token-com-segurança)
- [Passo 3: instalar as skills](#passo-3-instalar-as-skills)
- [Primeiro uso](#primeiro-uso)
- [Skill 1: Métricas da Meta Ads](#skill-1-métricas-da-meta-ads)
- [Skill 2: Variações de anúncio](#skill-2-variações-de-anúncio)
- [Skill 3: Tradução de banners](#skill-3-tradução-de-banners)
- [Fluxo de um dia de trabalho](#fluxo-de-um-dia-de-trabalho)
- [Como adaptar ao seu negócio](#como-adaptar-ao-seu-negócio)
- [Problemas comuns](#problemas-comuns)
- [Perguntas frequentes](#perguntas-frequentes)
- [Aviso](#aviso)

---

## Recomendo usar com o OpenBot

Estas skills foram feitas para agentes do **[OpenBot](https://openbot.run)** e é nele que eu uso. Ele é um aplicativo gratuito para computador que roda agentes de IA como uma equipe, usando o plano do ChatGPT, Claude, Gemini ou Grok que você já paga, ou um modelo próprio.

Por que combina com este pacote:

- cada agente tem a sua pasta de trabalho e o seu cofre de segredos, então o token da Meta fica guardado à parte;
- o agente tem acesso a terminal, navegador e leitura de imagens, que são os requisitos das skills;
- dá para agendar rotinas, como "resultado de ontem" todos os dias de manhã;
- código e site: [github.com/nightly-labs/openbot](https://github.com/nightly-labs/openbot).

As skills também funcionam em outros agentes. O passo a passo de cada um está em [Instalar as skills](#passo-3-instalar-as-skills).

---

## O que tem aqui

| Skill | Pasta | O que faz |
|---|---|---|
| Métricas da Meta Ads | [`skills/lumini-metricas-meta-ads`](skills/lumini-metricas-meta-ads/SKILL.md) | Consulta gasto, vendas, custo por venda e posicionamentos pela Graph API, só leitura |
| Variações de anúncio | [`skills/lumini-variacoes-de-anuncio`](skills/lumini-variacoes-de-anuncio/SKILL.md) | Analisa a conta, a LP e o checkout, apresenta um plano e, após aprovação, cria artes e copy a partir do anúncio campeão |
| Tradução de banners | [`skills/lumini-traducao-de-banners`](skills/lumini-traducao-de-banners/SKILL.md) | Traduz ou refaz o texto de banners e topos de checkout a partir de um molde HTML, com letras nítidas |

Cada skill é um único arquivo `SKILL.md`, em texto. Dá para ler inteiro em poucos minutos e editar do seu jeito.

## Como as skills trabalham juntas

```
   MÉTRICAS                  VARIAÇÕES                    BANNERS
 ┌──────────────┐        ┌────────────────┐        ┌────────────────┐
 │ o que está   │  ───►  │ criar variações│  ───►  │ adaptar textos │
 │ funcionando? │        │ do campeão     │        │ e idiomas      │
 └──────────────┘        └────────────────┘        └────────────────┘
   só leitura              plano + aprovação         molde HTML → PNG
```

1. **Métricas** mostram qual anúncio vende e qual não vende.
2. **Variações** partem do campeão e mudam uma coisa por vez, depois que você aprova o plano.
3. **Banners** ajustam as peças para outro idioma ou formato, sem borrar o texto.

Você pode usar cada skill sozinha.

## Regras de segurança embutidas

Estas regras já estão escritas nas skills:

| Regra | Onde |
|---|---|
| Só lê a conta. Não cria, pausa, edita nem arquiva nada sem pedido explícito | Métricas |
| O token nunca é impresso, repetido no chat nem gravado em arquivo | Métricas e Variações |
| Código roda em diretório temporário e com `python3 -I` (modo isolado) | Métricas |
| A página de vendas é lida sem executar scripts | Variações |
| Nenhuma arte é gerada antes de você aprovar o plano | Variações |
| Nada é publicado na Meta sem pedido | Variações |
| Nada é enviado a checkouts ou gerenciadores sem pedido | Banners |
| O que não foi verificado é dito como não verificado | Todas |

## Requisitos

| Item | Para quê | Skill |
|---|---|---|
| Agente de IA com acesso a terminal | rodar `curl` e Python | Métricas e Variações |
| Python 3 | processar os dados da API | Métricas e Variações |
| Token de acesso da Meta com permissão de leitura | consultar os insights | Métricas e Variações |
| Chromium via Playwright | renderizar artes e banners | Variações e Banners |
| Capacidade de ler imagens | o agente conferir o PNG gerado | Variações e Banners |
| Acesso ao navegador ou à web | abrir a página de vendas e o checkout | Variações |

Para instalar o Chromium do Playwright:

```bash
npx playwright install chromium
```

## Passo 1: criar o token da Meta (somente leitura)

A recomendação é usar um **usuário do sistema** (System User) com permissão só de leitura, em vez do seu login pessoal. Assim, mesmo que o token vaze, ninguém consegue alterar suas campanhas.

1. Abra as **Configurações do negócio** no Gerenciador de Negócios da Meta.
2. Vá em **Usuários → Usuários do sistema** e crie um usuário.
3. Em **Adicionar ativos**, atribua a conta de anúncios ao usuário com acesso apenas para **ver o desempenho**.
4. Clique em **Gerar token**, escolha o aplicativo e marque só a permissão **`ads_read`**.
5. Copie o token e guarde no próximo passo.

> Os nomes dos menus mudam de tempos em tempos. Se algo não estiver igual, procure pela documentação atual da Meta sobre "usuários do sistema" e "tokens de acesso".

## Passo 2: guardar o token com segurança

As skills esperam o token em uma variável chamada **`META_SYSTEM_USER_TOKEN`**.

- **OpenBot:** guarde no cofre de segredos do agente com esse nome.
- **Claude Code ou outro agente:** coloque em uma variável de ambiente do seu computador ou servidor, fora de qualquer repositório.

**Nunca** cole o token no chat, em arquivos do projeto ou em prints.

## Passo 3: instalar as skills

### Opção A: OpenBot

1. Crie um agente chamado **Lumini Gestor de Tráfego**.
2. Ative o acesso a terminal e a navegador para ele.
3. Para cada skill, abra o `SKILL.md`, copie o conteúdo e peça ao agente: **"Salve isto como uma skill"**, colando o texto.

### Opção B: Claude Code

**macOS e Linux**

```bash
git clone https://github.com/HROSHEY/Lumini-Gestor-de-Trafego.git
mkdir -p ~/.claude/skills
cp -r Lumini-Gestor-de-Trafego/skills/* ~/.claude/skills/
```

**Windows (PowerShell)**

```powershell
git clone https://github.com/HROSHEY/Lumini-Gestor-de-Trafego.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse -Force .\Lumini-Gestor-de-Trafego\skills\* "$HOME\.claude\skills\"
```

Abra uma sessão nova do Claude Code para as skills aparecerem.

### Opção C: outro agente

Cole o conteúdo de cada `SKILL.md` nas instruções do agente, ou carregue cada um como skill, se o seu agente permitir.

### Sem Git

Clique em **Code → Download ZIP** no topo da página, extraia e use as pastas dentro de `skills`.

## Primeiro uso

Comece com uma consulta pequena, para confirmar que o token funciona:

```
Quanto gastei ontem na conta de anúncios e quantas vendas vieram?
```

O agente deve pedir para você confirmar a conta e o Pixel, consultar a API e comparar com a sua plataforma de vendas.

## Skill 1: Métricas da Meta Ads

**Quando usar:** quando você quer saber o resultado de campanhas.

**O que ela faz, em ordem:**

1. Confirma a conta de anúncios e o Pixel do produto.
2. Carrega o token sem mostrá-lo.
3. Roda o código em diretório temporário e em modo isolado.
4. Consulta gasto, impressões, cliques, ações e valores, com quebra por posicionamento.
5. Conta as compras com cuidado, porque a Meta costuma duplicá-las.
6. Compara com os registros da sua plataforma de vendas, que é a fonte de verdade.
7. Separa por posicionamento e confere se a soma bate com o total.
8. Só lê: não altera nada.

**Ela também avisa quando:**

- o dia ainda está em andamento (resultado parcial, com o horário da coleta);
- o anúncio é novo demais para decidir cortar;
- a moeda da conta é diferente da moeda da oferta;
- há poucas vendas, e uma venda muda muito o resultado.

**Exemplos de pedido:**

```
Resultado de ontem por posicionamento.
```
```
Compare os últimos 7 dias com a Hotmart e me diga se os números batem.
```
```
Qual anúncio gastou mais sem vender?
```

**Como vem a resposta:** resultado principal primeiro (gasto, vendas confirmadas, custo por venda), tabela com total e posicionamentos, fonte de cada número e uma ação sugerida.

## Skill 2: Variações de anúncio

**Quando usar:** quando você quer testar novos criativos a partir do que já vende.

**O que ela faz, em ordem:**

1. Lê a conta (só leitura) e extrai gasto, CPM, CPC de link, inícios de checkout, vendas e ROAS por anúncio e posicionamento.
2. Identifica o **campeão**: mais vendas reais e menor custo por venda.
3. Lê a página de vendas sem executar scripts e confere promessa, preço e botões de compra.
4. Abre o checkout e confere forma de pagamento padrão, preço final e campos exigidos.
5. Valida o preço e o histórico antes de usar "de X por Y".
6. **Apresenta um plano e espera a sua aprovação.**
7. Gera as artes em HTML/CSS e renderiza em PNG, mudando só o gancho do título e do subtítulo.
8. Escreve a copy a partir do texto que já vende, com texto principal, título, descrição e CTA.
9. Não publica nada na Meta.

**Formatos de arte:** 1080×1080 (1:1), 1080×1350 ou 1086×1448 (4:5) e 1080×1920 (9:16, stories e reels).

**Por que as artes não saem de IA de imagem:** modelos de imagem costumam errar acentos e números. O texto é escrito em HTML e renderizado, então sai exato.

**Ganchos usados nas variações:** dinheiro, raiva ou desejo, uma variável por vez.

**Exemplo de pedido:**

```
Crie 3 variações do anúncio campeão para stories. Antes, me mostre o plano.
```

## Skill 3: Tradução de banners

**Quando usar:** para traduzir ou refazer o texto de banners, topos de checkout e artes parecidas.

**O que ela faz, em ordem:**

1. Localiza o molde HTML do banner ou o reconstrói em HTML/CSS.
2. Troca o texto no código e ajusta fontes e quebras de linha para o novo idioma.
3. Renderiza em PNG nas dimensões exatas (por exemplo, 1200×360 para topo de checkout).
4. Abre o PNG e confere cada palavra antes de entregar.
5. Entrega o PNG e o molde HTML salvo, para você editar depois.

**Regra de ouro:** nunca apaga nem sobrepõe texto direto sobre PNG ou JPG pronto. Isso deixa resíduo e borra as letras.

**Exemplos de pedido:**

```
Traduza este banner de checkout para o espanhol, em 1200x360.
```
```
Troque o preço do banner e mantenha o resto igual.
```

## Fluxo de um dia de trabalho

| Quando | Skill | Pedido |
|---|---|---|
| Manhã | Métricas | "Resultado de ontem por posicionamento." |
| Depois da análise | Variações | "Crie variações do campeão para o que mais vendeu." |
| Aprovou o plano | Variações | "Aprovado, pode gerar as artes e a copy." |
| Vai vender em outro idioma | Banners | "Traduza o banner do checkout para o espanhol." |

## Como adaptar ao seu negócio

Edite os `SKILL.md` conforme a sua realidade:

| Quero mudar | Onde |
|---|---|
| Plataforma de vendas usada na conferência | Métricas, passo 6 |
| Períodos padrão da consulta | Variações, passo 1 |
| Ganchos das variações | Variações, passo 7 |
| Formatos de arte | Variações, passo 7 |
| Dimensões de banner | Banners, passo 3 |

## Problemas comuns

| Problema | O que fazer |
|---|---|
| Erro de autenticação na API | o token expirou ou não tem acesso à conta; gere outro |
| Resposta vazia | confira a conta, o período e se o usuário do sistema tem acesso a ela |
| A Meta mostra mais vendas que a plataforma | é comum, porque a Meta duplica compras; a skill mostra os dois números |
| Letras borradas no banner | o agente deve renderizar o molde HTML em PNG; peça para refazer |
| Chromium não abre | rode `npx playwright install chromium` |
| O agente quer editar a campanha | as skills dizem para só ler; lembre o agente da regra |
| O agente pede o token no chat | não envie; configure como variável de ambiente ou cofre |

## Perguntas frequentes

**Elas mexem nas minhas campanhas?**
Não. As skills mandam apenas ler. Criar, pausar ou editar só acontece se você pedir de forma explícita.

**Preciso saber programar?**
Não. Você configura o token uma vez e depois conversa com o agente.

**O token fica no repositório?**
Não, e nunca deve ficar. Aqui só existe o nome da variável.

**Funciona fora do Brasil?**
Sim, ajustando a moeda, o idioma e a plataforma de vendas nos `SKILL.md`.

**Posso usar com outra plataforma além da Meta?**
Estas skills são para Meta Ads.

## Aviso

- Confira sempre os números antes de decidir sobre verba. Agentes de IA podem errar.
- Respeite as políticas de publicidade da Meta e as leis aplicáveis.
- Não há promessa de resultado, de vendas ou de lucro.
- Revise o plano de testes antes de aprovar qualquer gasto.

---

**Lumini Gestor de Tráfego** · Gostou? Deixe uma ⭐ no repositório, compartilhe com quem anuncia e **siga [@lumina_company](https://www.instagram.com/lumina_company/)**.
