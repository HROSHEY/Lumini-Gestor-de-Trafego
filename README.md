# Lumini Gestor de Tráfego

> Um **agente gestor de tráfego** para a Meta Ads. Ele **lê os números**, **cria variações de anúncio a partir do campeão**, **refaz banners com texto nítido** e, com o app da Meta configurado, **otimiza as campanhas** da sua conta. Tudo com aprovação sua antes de qualquer mudança que mexa em verba.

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
- [Dois modos: analista e gestor](#dois-modos-analista-e-gestor)
- [Passo 1: criar o app e o token da Meta](#passo-1-criar-o-app-e-o-token-da-meta)
- [Passo 2: guardar o token com segurança](#passo-2-guardar-o-token-com-segurança)
- [Passo 3: instalar as skills](#passo-3-instalar-as-skills)
- [Primeiro uso](#primeiro-uso)
- [Skill 1: Métricas da Meta Ads](#skill-1-métricas-da-meta-ads)
- [Skill 2: Variações de anúncio](#skill-2-variações-de-anúncio)
- [Skill 3: Tradução de banners](#skill-3-tradução-de-banners)
- [Modo gestor: otimização de campanhas](#modo-gestor-otimização-de-campanhas)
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

## Dois modos: analista e gestor

O mesmo agente pode trabalhar em dois níveis, conforme a permissão do token que você der a ele:

| | **Modo analista** | **Modo gestor** |
|---|---|---|
| O que faz | lê resultados, cria artes e copy, traduz banners | tudo do analista, e também **altera as campanhas** (pausar, ativar, ajustar orçamento, duplicar, criar) |
| Permissão do token | `ads_read` | `ads_read` + `ads_management` |
| Risco | baixo: não consegue mexer na conta | **mexe em dinheiro**: use as regras do [modo gestor](#modo-gestor-otimização-de-campanhas) |
| Recomendado para | começar e testar | quando você já confia nas análises do agente |

O jeito completo de usar este repositório é o **modo gestor**: o agente analisa, propõe, você aprova e ele executa.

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
| No modo analista, só lê a conta. No modo gestor, só cria, pausa ou edita com pedido explícito e aprovação | Métricas e modo gestor |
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
| App da Meta (modo gestor) | gerar o token de gestão e usar o MCP de anúncios | Modo gestor |
| Token de acesso da Meta (leitura ou gestão) | consultar os insights e, no modo gestor, alterar campanhas | Métricas, Variações e modo gestor |
| Chromium via Playwright | renderizar artes e banners | Variações e Banners |
| Capacidade de ler imagens | o agente conferir o PNG gerado | Variações e Banners |
| (Opcional) assinatura ou API do Gemini | gerar a imagem de base dos criativos | Variações |
| Acesso ao navegador ou à web | abrir a página de vendas e o checkout | Variações |

Para instalar o Chromium do Playwright:

```bash
npx playwright install chromium
```

## Passo 1: criar o app e o token da Meta

O agente fala com a Meta por um **token de usuário do sistema** (System User), gerado a partir de um **app** da Meta. Você faz isto uma vez.

> Os nomes dos menus mudam de tempos em tempos. Se algo não estiver igual, siga a documentação atual da Meta sobre "criar app", "usuários do sistema" e "tokens de acesso".

### 1.1 Criar o app

1. Acesse [developers.facebook.com](https://developers.facebook.com) com a conta que administra o seu negócio.
2. Vá em **Meus apps → Criar app**.
3. Escolha o tipo de app voltado a **negócios** e dê um nome, por exemplo "Lumini Gestor".
4. **Vincule o app ao portfólio empresarial** (Gerenciador de Negócios) que é dono da conta de anúncios. Sem esse vínculo, o token não enxerga a conta.

### 1.2 Criar o usuário do sistema

1. Abra as **Configurações do negócio** no Gerenciador de Negócios.
2. Vá em **Usuários → Usuários do sistema** e crie um usuário.
3. Em **Adicionar ativos**, atribua a conta de anúncios ao usuário:
   - **modo analista:** acesso apenas para **ver o desempenho**;
   - **modo gestor:** acesso para **gerenciar campanhas**.

### 1.3 Gerar o token

1. No usuário do sistema, clique em **Gerar token** e escolha o app criado.
2. Marque as permissões:
   - **modo analista:** só `ads_read`;
   - **modo gestor:** `ads_read` e `ads_management`.
3. Copie o token e guarde no próximo passo.

> **Recomendo dois usuários do sistema:** um só de leitura (`ads_read`) para consultas do dia a dia e outro com gestão, que o agente usa apenas quando você manda alterar algo. Se o token de gestão vazar, o estrago é maior, e você pode revogá-lo sem perder o de leitura.

### 1.4 Conectar ao MCP de anúncios da Meta (modo gestor)

Para alterar campanhas, o agente pode usar o **servidor MCP de anúncios da Meta** (`https://mcp.facebook.com/ads`), autenticando com o token de gestão. No OpenBot, adicione-o como servidor MCP e informe o token guardado no cofre, seguindo a documentação do aplicativo. Com ele, o agente consegue, por exemplo, ativar e pausar, editar, duplicar e criar campanhas, conjuntos e anúncios.

Se a Meta pedir mais algum passo para liberar esse uso (como verificação do negócio ou revisão do app), siga a orientação dela.

## Passo 2: guardar o token com segurança

As skills esperam o token em uma variável chamada **`META_SYSTEM_USER_TOKEN`**.

- **OpenBot:** guarde no cofre de segredos do agente com esse nome.
- **Claude Code ou outro agente:** coloque em uma variável de ambiente do seu computador ou servidor, fora de qualquer repositório.

**Nunca** cole o token no chat, em arquivos do projeto ou em prints.

## Passo 3: instalar as skills

### Opção A: OpenBot

1. Crie um agente chamado **Lumini Gestor de Tráfego**, que é o seu gestor de tráfego.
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

**Por que o texto da arte não sai de IA de imagem:** modelos de imagem costumam errar acentos e números. O texto (título, preço, botão) é escrito em HTML e renderizado, então sai exato.

> ### 💡 Dica: o agente também gera os criativos com o Gemini
>
> No meu gestor de tráfego, o agente roda com a **minha assinatura do Gemini** e **gera as imagens dos criativos**. Você também pode fazer isso com a **API do Gemini**.
>
> **Como combinar:** o Gemini cria a imagem de base e o texto entra por cima em HTML/CSS, como a skill já manda. Assim você tem a arte completa, com letras certas, sem designer e sem abrir editor.
>
> **Por que isso é um diferencial:** o mesmo agente que lê o resultado, escolhe o campeão e propõe a variação também **produz o criativo**. Você sai do relatório direto para a arte pronta.
>
> Guarde a chave da API do Gemini no cofre do agente, como faz com o token da Meta. Nunca cole no chat.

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

## Modo gestor: otimização de campanhas

Com o token de gestão e o MCP conectados, o agente deixa de só relatar e passa a **cuidar das campanhas**.

**O que ele pode fazer** (sempre com você pedindo e aprovando):

- encontrar anúncios que gastam sem vender e propor pausar;
- propor aumentar ou reduzir orçamento, com base no custo por venda;
- duplicar o anúncio campeão para testar variações;
- criar campanhas, conjuntos e anúncios quando você pedir;
- aplicar a mudança aprovada e dizer exatamente o que foi alterado.

**Regras para trabalhar com segurança:**

| # | Regra | Por quê |
|---|---|---|
| 1 | O agente propõe, você aprova e só então ele executa | alterações afetam a verba |
| 2 | Uma mudança por vez | assim dá para saber o que causou o resultado |
| 3 | Não cortar anúncio com poucos dados | evita matar um anúncio bom cedo demais |
| 4 | Confirmar as vendas na sua plataforma de checkout | a Meta costuma contar compra em duplicidade |
| 5 | Não criar nada na conta por iniciativa própria (campanhas, conversões, públicos) | você controla o que existe na sua conta |
| 6 | Anotar o que mudou, com antes e depois | permite desfazer e aprender |
| 7 | Definir um limite de gasto na própria conta de anúncios | rede de proteção independente do agente |

As regras 2, 3 e 4 já estão nas skills de métricas e variações. As demais são recomendações: escreva-as nas instruções do seu agente.

**Exemplos de pedido:**

```
Analise os últimos 7 dias e me proponha otimizações. Não altere nada ainda.
```
```
Aprovado: pause os anúncios 3 e 5 e me mostre o antes e depois.
```
```
Duplique o anúncio campeão e crie uma variação só com um gancho novo no título.
```

## Fluxo de um dia de trabalho

| Quando | Skill | Pedido |
|---|---|---|
| Manhã | Métricas | "Resultado de ontem por posicionamento." |
| Depois da análise | Modo gestor | "Proponha otimizações. Não altere nada ainda." |
| Aprovou as otimizações | Modo gestor | "Aprovado, aplique e me mostre o antes e depois." |
| Quer testar criativos | Variações | "Crie variações do campeão para o que mais vendeu." |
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
| O agente quer editar a campanha sem você pedir | lembre a regra de pedir aprovação; no modo analista, use um token só com `ads_read` |
| O agente não consegue alterar a campanha | o token precisa de `ads_management` e o usuário do sistema precisa de acesso para gerenciar a conta |
| O agente pede o token no chat | não envie; configure como variável de ambiente ou cofre |

## Perguntas frequentes

**Elas mexem nas minhas campanhas?**
No modo analista, não: o token só lê. No modo gestor, o agente pode alterar campanhas, mas apenas quando você pede e aprova.

**Preciso saber programar?**
Não. Você cria o app e o token uma vez e depois conversa com o agente.

**Preciso criar um app na Meta?**
Sim, o token do usuário do sistema nasce de um app. Veja o [Passo 1](#passo-1-criar-o-app-e-o-token-da-meta).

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
- No modo gestor, o agente mexe em dinheiro de verdade. Comece com orçamento baixo e limite de gasto na conta.

---

**Lumini Gestor de Tráfego** · Gostou? Deixe uma ⭐ no repositório, compartilhe com quem anuncia e **siga [@lumina_company](https://www.instagram.com/lumina_company/)**.
