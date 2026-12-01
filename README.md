# Lumini Gestor de Tráfego

> Um **agente gestor de tráfego** para a Meta Ads. Ele **lê os números**, **cria variações de anúncio a partir do campeão**, **refaz banners com texto nítido** e, com o app da Meta configurado, **otimiza as campanhas e publica os anúncios** da sua conta. Você escolhe quanto ele faz sozinho: só analisar, agir com a sua aprovação ou **trabalhar por você**, dentro dos limites que você definir.

**Para:** OpenBot, Claude Code e qualquer agente que aceite skills ou instruções personalizadas · **Idioma:** português · **Versão:** 2.1.0 ([histórico](CHANGELOG.md))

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
- [Um agente completo: pesquisar, pensar, criar e publicar](#um-agente-completo-pesquisar-pensar-criar-e-publicar)
- [O que tem aqui](#o-que-tem-aqui)
- [Níveis de autonomia](#níveis-de-autonomia)
- [Como as skills trabalham juntas](#como-as-skills-trabalham-juntas)
- [Regras de segurança embutidas](#regras-de-segurança-embutidas)
- [Requisitos](#requisitos)
- [Passo 1: criar o app e o token da Meta](#passo-1-criar-o-app-e-o-token-da-meta)
- [Passo 2: guardar o token com segurança](#passo-2-guardar-o-token-com-segurança)
- [Passo 3: configurar a sua conta](#passo-3-configurar-a-sua-conta)
- [Passo 4: instalar as skills](#passo-4-instalar-as-skills)
- [Primeiro uso](#primeiro-uso)
- [Skill 1: Métricas da Meta Ads](#skill-1-métricas-da-meta-ads)
- [Skill 2: Variações de anúncio](#skill-2-variações-de-anúncio)
- [Skill 3: Tradução de banners](#skill-3-tradução-de-banners)
- [Skill 4: Otimização de campanhas](#skill-4-otimização-de-campanhas)
- [Skill 5: Publicação de anúncios](#skill-5-publicação-de-anúncios)
- [Fluxo de um dia de trabalho](#fluxo-de-um-dia-de-trabalho)
- [Como adaptar ao seu negócio](#como-adaptar-ao-seu-negócio)
- [Estrutura do repositório](#estrutura-do-repositório)
- [Testes](#testes)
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

As skills também funcionam em outros agentes. O passo a passo de cada um está em [Instalar as skills](#passo-4-instalar-as-skills).

## Um agente completo: pesquisar, pensar, criar e publicar

A ideia é ter um agente que **trabalha por você**, não só um relatório. Cada etapa tem a sua skill:

| Etapa | O que o agente faz | Skill |
|---|---|---|
| **Pesquisar** | acha ofertas que estão escalando e lê o resultado das suas campanhas | [Lumina Miner](https://github.com/HROSHEY/Lumina-Miner) e Métricas |
| **Pensar** | diagnostica, decide o que pausar, escalar ou testar | Otimização |
| **Criar** | faz as artes, a copy e os banners | Variações e Banners |
| **Publicar** | sobe os anúncios, confere e ativa | Publicação |

Você escolhe, no [arquivo de configuração](config/config.exemplo.md), **quanto ele faz sozinho** (veja [Níveis de autonomia](#níveis-de-autonomia)).

## O que tem aqui

| Skill | Pasta | O que faz |
|---|---|---|
| Métricas da Meta Ads | [`skills/lumini-metricas-meta-ads`](skills/lumini-metricas-meta-ads/SKILL.md) | Consulta gasto, vendas, custo por venda e posicionamentos pela Graph API, só leitura, e confere com a plataforma de vendas |
| Variações de anúncio | [`skills/lumini-variacoes-de-anuncio`](skills/lumini-variacoes-de-anuncio/SKILL.md) | Analisa conta, página e checkout, apresenta um plano e, após aprovação, cria artes e copy a partir do campeão |
| Tradução de banners | [`skills/lumini-traducao-de-banners`](skills/lumini-traducao-de-banners/SKILL.md) | Traduz ou refaz o texto de banners e topos de checkout, com letras nítidas e dimensões exatas |
| Otimização de campanhas | [`skills/lumini-otimizacao-de-campanhas`](skills/lumini-otimizacao-de-campanhas/SKILL.md) | Diagnostica, propõe (pausar, escalar, ajustar, duplicar) e executa conforme o nível de autonomia: com a sua aprovação ou sozinho, dentro de limites |
| Publicação de anúncios | [`skills/lumini-publicacao-de-anuncios`](skills/lumini-publicacao-de-anuncios/SKILL.md) | Cria e publica anúncios na Meta: cria pausado, confere, e ativa com a sua aprovação ou sozinho, dentro de limites |

Além das skills, o repositório traz:

| Item | Para quê |
|---|---|
| [`config/config.exemplo.md`](config/config.exemplo.md) | Arquivo de configuração da sua conta (metas, regras, plataforma de vendas), sem expor seus dados |
| `scripts/insights.py` | Consulta à Meta pronta e testada, só leitura |
| `scripts/render.py` | Renderiza arte e banner em PNG nas dimensões exatas |
| `scripts/preparar.py` | Confere a imagem e a página de destino e monta o link com UTM, antes de publicar |
| `assets/criativo.html` e `assets/banner-checkout.html` | Modelos prontos de arte |
| [`docs/armadilhas.md`](docs/armadilhas.md) | Lições reais sobre medição, campanha, criativo e segurança |
| [`testes/`](testes/prompts-de-teste.md) | Testes automáticos e prompts para conferir as skills |

## Níveis de autonomia

Você decide quanto o agente faz **sozinho**, no campo `nivel_de_autonomia` do [arquivo de configuração](config/config.exemplo.md):

| | **analista** | **aprovar** (padrão) | **autonomo** |
|---|---|---|---|
| Permissão do token | `ads_read` | `ads_read` + `ads_management` | `ads_read` + `ads_management` |
| Lê e analisa | sim | sim | sim |
| Cria arte e copy | sim | sim | sim |
| Publica anúncios | não: você sobe | cria **pausado** e espera o seu "pode ativar" | cria, confere e **ativa sozinho** |
| Pausa, escala e ajusta | só propõe | executa o que você aprovar | executa sozinho o que for permitido |
| Quando avisa | antes de tudo | antes de cada ação | **depois**, num relatório |
| Risco | baixo | médio | **mexe em dinheiro sozinho** |

**O objetivo é o agente trabalhar por você.** Por isso o nível **autônomo** existe: ele analisa, cria, publica e otimiza sem você apertar nenhum botão. Mas ele só liga com **limites seus**, todos obrigatórios:

- teto de gasto por dia e orçamento máximo por anúncio novo;
- máximo de anúncios novos e de mudanças por dia;
- o que ele **pode** fazer (publicar, ativar, pausar, alterar orçamento, duplicar, criar campanha);
- o que ele **nunca** toca (por exemplo, o campeão);
- horário de trabalho e condições de parada.

Se faltar qualquer limite, ou se o **interruptor** estiver desligado, o agente volta sozinho para o nível **aprovar**.

**Como ligar o autônomo com segurança:**

1. Rode alguns dias no nível **aprovar** e confira se as propostas fazem sentido.
2. Preencha os limites com valores **baixos** e vá subindo conforme ganhar confiança.
3. Configure também um **limite de gasto na própria conta de anúncios**, na Meta. É a rede de proteção que não depende do agente.
4. Leia o relatório que o agente entrega ao final de cada execução.
5. Para parar tudo na hora, mude o `interruptor` para `desligado`.

## Como as skills trabalham juntas

```
  MÉTRICAS ──► OTIMIZAÇÃO ──► VARIAÇÕES ──► BANNERS ──► PUBLICAÇÃO
  o que está   o que fazer     novos         adaptar      subir, conferir
  vendendo?    agora?          criativos     idioma       e ativar
```

1. **Métricas** mostram qual anúncio vende e qual não vende (só leitura).
2. **Otimização** decide o que pausar, escalar ou testar.
3. **Variações** criam novos criativos a partir do campeão.
4. **Banners** ajustam as peças para outro idioma ou formato, sem borrar o texto.
5. **Publicação** sobe os anúncios, confere e ativa.

Em cada passo que mexe na conta, o **nível de autonomia** decide se o agente espera o seu "sim" ou age sozinho dentro dos limites. Você pode usar cada skill sozinha.

## Regras de segurança embutidas

Estas regras já estão escritas nas skills e nos scripts:

| Regra | Onde |
|---|---|
| No nível analista, só lê. No aprovar, só altera com o seu "sim". No autônomo, só age dentro dos limites que você definiu | Todas |
| O nível autônomo só liga com **todos os limites** preenchidos e o interruptor ligado; senão volta para aprovar | Publicação e Otimização |
| Anúncios novos são criados **pausados** e conferidos antes de ativar | Publicação |
| O script de conferência bloqueia imagem do tamanho errado e página de destino que não abre | `preparar.py` |
| Nunca tenta contornar a revisão da Meta, nunca apaga e não toca no campeão | Publicação e Otimização |
| Paradas obrigatórias: teto de gasto, restrição na conta, reprovações seguidas e custo acima do teto | Publicação |
| O token **nunca** é impresso, repetido no chat nem gravado em arquivo | Todas |
| O token vai no **cabeçalho** da requisição, nunca na URL | `insights.py` |
| O script só faz requisições `GET` e recusa seguir um link de outro servidor | `insights.py` |
| Código roda em diretório temporário e com `python3 -I` (modo isolado) | Métricas e Variações |
| A página de vendas é lida sem executar scripts | Variações |
| No nível aprovar, nenhuma arte é gerada antes de você aprovar o plano | Variações |
| Nada é publicado fora do que o nível de autonomia permite | Variações, Otimização e Publicação |
| Nada é enviado a checkouts ou gerenciadores sem pedido | Banners |
| Uma mudança por vez, com intervalo mínimo entre mudanças | Otimização |
| O que não foi verificado é dito como não verificado | Todas |

## Requisitos

| Item | Para quê | Skill |
|---|---|---|
| Agente de IA com acesso a terminal | rodar os scripts e o `curl` | Todas |
| Python 3.8 ou mais novo | `insights.py` e `render.py` (só biblioteca padrão, sem `pip install`) | Todas |
| App da Meta (modo gestor) | gerar o token de gestão e usar o MCP de anúncios | Otimização |
| Token de acesso da Meta (leitura ou gestão) | consultar os insights e, no modo gestor, alterar campanhas | Métricas, Variações e Otimização |
| Chromium do Playwright, Chrome ou Edge | renderizar artes e banners em PNG | Variações e Banners |
| Capacidade de ler imagens | o agente conferir o PNG gerado | Variações e Banners |
| Acesso ao navegador ou à web | abrir a página de vendas e o checkout | Variações |
| (Opcional) assinatura ou API do Gemini | gerar a imagem de base dos criativos | Variações |

Para instalar o Chromium do Playwright (que inclui o `chrome-headless-shell`, o jeito mais confiável de renderizar em servidores):

```bash
npx playwright install chromium
```

O `render.py` procura sozinho o navegador. Se precisar, aponte o caminho com a variável `CHROME_PATH`.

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
- **Claude Code ou outro agente:** coloque em uma variável de ambiente do seu computador ou servidor, fora de qualquer repositório. Se preferir um arquivo, aponte-o com `META_SYSTEM_USER_TOKEN_FILE` (o script lê só a primeira linha).

**Nunca** cole o token no chat, em arquivos do projeto ou em prints.

## Passo 3: configurar a sua conta

As skills leem um arquivo com os dados da **sua** operação: conta de anúncios, plataforma de vendas, metas, regras e padrão de nomes.

1. Copie [`config/config.exemplo.md`](config/config.exemplo.md) e salve como `lumini-config.md`.
2. Preencha os campos. Os valores de regras de otimização são **sugestões**: ajuste ao seu negócio.
3. Deixe o arquivo em um destes lugares (o agente procura nesta ordem):
   1. no caminho da variável `LUMINI_CONFIG`;
   2. como `lumini-config.md` na pasta de trabalho do agente;
   3. em `~/.lumini/config.md` (no Windows, `%USERPROFILE%\.lumini\config.md`).

Se faltar algum campo, o agente pergunta e oferece salvar a resposta. A seção **Autonomia** define o que ele pode fazer sozinho. **Não publique o arquivo preenchido:** o `.gitignore` já o ignora.

## Passo 4: instalar as skills

### Opção A: OpenBot

1. Crie um agente chamado **Lumini Gestor de Tráfego**, que é o seu gestor de tráfego.
2. Ative o acesso a terminal e a navegador para ele.
3. Peça ao agente: **"Clone https://github.com/HROSHEY/Lumini-Gestor-de-Trafego na sua pasta de trabalho e instale como skills cada pasta de `skills/`, com todos os arquivos (scripts, assets e referências)."**
4. Guarde o token no cofre do agente (Passo 2) e coloque o `lumini-config.md` na pasta de trabalho dele (Passo 3).

### Opção B: Claude Code

**macOS e Linux**

```bash
git clone https://github.com/HROSHEY/Lumini-Gestor-de-Trafego.git
mkdir -p ~/.claude/skills ~/.lumini
cp -r Lumini-Gestor-de-Trafego/skills/* ~/.claude/skills/
cp Lumini-Gestor-de-Trafego/config/config.exemplo.md ~/.lumini/config.md
```

**Windows (PowerShell)**

```powershell
git clone https://github.com/HROSHEY/Lumini-Gestor-de-Trafego.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills","$HOME\.lumini" | Out-Null
Copy-Item -Recurse -Force .\Lumini-Gestor-de-Trafego\skills\* "$HOME\.claude\skills\"
Copy-Item .\Lumini-Gestor-de-Trafego\config\config.exemplo.md "$HOME\.lumini\config.md"
```

Edite o `config.md` que você copiou e abra uma sessão nova do Claude Code para as skills aparecerem.

### Opção C: outro agente

Cole o conteúdo de cada `SKILL.md` nas instruções do agente, ou carregue cada pasta como skill, se o seu agente permitir. Mantenha junto os arquivos de `scripts`, `assets` e `referencias`, porque os `SKILL.md` apontam para eles.

### Sem Git

Clique em **Code → Download ZIP** no topo da página, extraia e use as pastas dentro de `skills`.

## Primeiro uso

Comece com uma consulta pequena, para confirmar que o token funciona:

```
Quanto gastei ontem na conta de anúncios e quantas vendas vieram?
```

O agente deve ler a configuração, consultar a Meta com o `insights.py` e comparar com a sua plataforma de vendas.

Para testar o script sozinho, sem o agente:

```bash
export META_SYSTEM_USER_TOKEN="cole_aqui_so_no_seu_terminal"
python3 -I skills/lumini-metricas-meta-ads/scripts/insights.py --conta act_SEU_ID --periodo yesterday --nivel ad
```

## Skill 1: Métricas da Meta Ads

**Quando usar:** quando você quer saber o resultado de campanhas. Frases que acionam: "como estamos?", "como foi ontem?", "quanto gastei?", "quais anúncios vendem?", "quais posicionamentos mais venderam?".

**O que ela faz, em ordem:**

1. Lê a sua configuração e confirma a conta e o Pixel.
2. Consulta a Meta pelo `insights.py`, com o token no cabeçalho, seguindo todas as páginas de resultado.
3. Escolhe **um só tipo de compra** (a Meta repete o mesmo evento com nomes diferentes) e calcula custo por venda, CTR, CPC e ROAS.
4. Compara com a sua plataforma de vendas, que é a fonte de verdade.
5. Separa por posicionamento e confere se a soma bate com o total.
6. Só lê: não altera nada.

**O script `insights.py`:**

```bash
python3 -I scripts/insights.py --conta act_123 --periodo yesterday --nivel ad
python3 -I scripts/insights.py --conta act_123 --periodo last_7d --nivel account --quebra dia
python3 -I scripts/insights.py --conta act_123 --desde 2026-11-27 --ate 2026-11-30 --quebra posicionamento
python3 -I scripts/insights.py --conta act_123 --periodo last_7d --janela 7d_click,1d_view --json
```

| Opção | Valores |
|---|---|
| `--nivel` | `account`, `campaign`, `adset`, `ad` |
| `--quebra` | `nenhuma`, `posicionamento`, `hora`, `dia` |
| `--periodo` | `today`, `yesterday`, `last_3d`, `last_7d`, `last_14d`, `last_28d`, `last_30d`, `this_month`, `last_month` |
| `--desde` / `--ate` | datas `AAAA-MM-DD` (use as duas) |
| `--janela` | janela de atribuição, por exemplo `7d_click,1d_view` |
| `--json` | imprime JSON em vez de tabela |
| `--versao` | versão da Graph API (padrão `v27.0`, ou a variável `META_GRAPH_VERSION`) |

**Ela também avisa quando:**

- o dia ainda está em andamento (resultado parcial, com o horário da coleta);
- o anúncio é novo demais para decidir cortar;
- a moeda da conta é diferente da moeda da oferta;
- há poucas vendas, e uma venda muda muito o resultado;
- a Meta mandou a mesma compra com nomes diferentes.

**Exemplos de pedido:**

```
Resultado de ontem por posicionamento.
```
```
Compare os últimos 7 dias com o checkout e me diga se os números batem.
```
```
Qual anúncio gastou mais sem vender?
```

**Como vem a resposta:** resultado por dia (gasto, vendas, líquido, sobra após anúncios, custo por venda), tabela por anúncio, posicionamentos com total, fonte de cada número e uma ação sugerida.

## Skill 2: Variações de anúncio

**Quando usar:** quando você quer testar novos criativos a partir do que já vende. Frases que acionam: "cria uma variação", "novos criativos", "copy para esse anúncio", "preciso de escala com criativos".

**O que ela faz, em ordem:**

1. Lê a conta (só leitura) e extrai gasto, CPM, CPC de link, inícios de checkout, vendas e ROAS por anúncio e posicionamento.
2. Identifica o **campeão**: mais vendas reais e menor custo por venda.
3. Lê a página de vendas sem executar scripts e confere promessa, preço e botões de compra.
4. Abre o checkout e confere forma de pagamento padrão, **preço final com taxas** e campos exigidos.
5. Valida o preço e o histórico antes de usar "de X por Y".
6. **Apresenta um plano** ([modelo](skills/lumini-variacoes-de-anuncio/referencias/plano-de-teste.md)) **e espera a sua aprovação.**
7. (Opcional) pede ao Gemini a **imagem de base**, sem texto ([guia](skills/lumini-variacoes-de-anuncio/referencias/imagem-base.md)).
8. Monta a arte em HTML e renderiza com o `render.py`, mudando só o gancho do título e do subtítulo ([ganchos](skills/lumini-variacoes-de-anuncio/referencias/ganchos.md)).
9. Escreve a copy a partir do texto que já vende, com texto principal, título, descrição e CTA.
10. Sugere nomes padronizados para campanha, conjunto e anúncio.
11. Não publica nada na Meta.

**Formatos de arte:** `1x1` (1080×1080), `4x5` (1080×1350), `4x5-alta` (1086×1448) e `9x16` (1080×1920, stories e reels). O 9x16 já reserva 250 px livres no topo e 340 px embaixo, por causa da interface do Stories e do Reels.

**Exemplos gerados pelos modelos** (com texto fictício, sem imagem de base):

<p>
  <img src="exemplos/criativo-4x5.png" alt="Exemplo de criativo 4x5" width="260">
  <img src="exemplos/criativo-9x16.png" alt="Exemplo de criativo 9x16" width="146">
</p>

**Renderizar uma arte:**

```bash
python3 -I scripts/render.py --html assets/criativo.html --formato 4x5 --saida arte.png \
  --var SELO="Oferta" --var TITULO="Seu título" --var SUBTITULO="Seu subtítulo" \
  --var PRECO_DE="de R$ 97" --var PRECO="R$ 27" --var CTA="Quero aproveitar" --var IMAGEM=base.png
```

O script confere as dimensões do PNG ao final. Marcadores, cores e fonte estão no comentário no topo do modelo.

> ### 💡 Dica: o agente também gera os criativos com o Gemini
>
> No meu gestor de tráfego, o agente roda com a **minha assinatura do Gemini** e **gera as imagens dos criativos**. Você também pode fazer isso com a **API do Gemini**.
>
> **Como combinar:** o Gemini cria a imagem de base e o texto entra por cima em HTML/CSS, como a skill já manda. Assim você tem a arte completa, com letras certas, sem designer e sem abrir editor.
>
> **Por que isso é um diferencial:** o mesmo agente que lê o resultado, escolhe o campeão e propõe a variação também **produz o criativo**. Você sai do relatório direto para a arte pronta.
>
> Guarde a chave da API do Gemini no cofre do agente, como faz com o token da Meta. Nunca cole no chat.

**Por que o texto da arte não sai de IA de imagem:** modelos de imagem costumam errar acentos e números. O texto (título, preço, botão) é escrito em HTML e renderizado, então sai exato.

**Exemplo de pedido:**

```
Crie 3 variações do anúncio campeão para stories. Antes, me mostre o plano.
```

## Skill 3: Tradução de banners

**Quando usar:** para traduzir ou refazer o texto de banners, topos de checkout e artes parecidas. Frases que acionam: "traduz esse banner", "refaz o banner do checkout", "as letras ficaram borradas".

**O que ela faz, em ordem:**

1. Localiza o molde HTML do banner ou o reconstrói em HTML/CSS.
2. Troca o texto no código e ajusta fontes e quebras de linha para o novo idioma.
3. Ajusta moeda e formato do preço ao país ([guia de idiomas](skills/lumini-traducao-de-banners/referencias/idiomas.md)).
4. Renderiza em PNG nas dimensões exatas (por exemplo, 1200×360 para topo de checkout).
5. Abre o PNG e confere cada palavra antes de entregar.
6. Entrega o PNG e o molde HTML salvo, para você editar depois.

**Regra de ouro:** nunca apaga nem sobrepõe texto direto sobre PNG ou JPG pronto. Isso deixa resíduo e borra as letras.

**Exemplo: o mesmo modelo em português e em espanhol**

<p>
  <img src="exemplos/banner-pt.png" alt="Banner de checkout em português" width="420"><br>
  <img src="exemplos/banner-es.png" alt="Banner de checkout em espanhol" width="420">
</p>

**Para a América Latina:** o espanhol costuma ocupar mais espaço (reserve cerca de 25% a 30% de folga), e o separador decimal muda entre países. Por isso o guia recomenda preços sem centavos quando o valor é redondo (por exemplo, `US$ 19`).

**Exemplos de pedido:**

```
Traduza este banner de checkout para o espanhol, em 1200x360.
```
```
Troque o preço do banner e mantenha o resto igual.
```

## Skill 4: Otimização de campanhas

**Quando usar:** quando você quer decidir o que fazer com as campanhas. Frases que acionam: "otimiza a campanha", "vale a pena pausar esse anúncio?", "como escalo?", "o que está faltando para vender mais?".

**Fluxo:** analisar → diagnosticar → propor → executar (**com a sua aprovação**, ou sozinho no nível autônomo) → conferir → registrar.

**O que ela faz, em ordem:**

1. Lê a configuração e **confere a medição** (se a Meta mostra mais vendas que o checkout, isso vem primeiro).
2. Lista o que mudou recentemente na conta: muitas mudanças em pouco tempo atrapalham a leitura.
3. Confere se o link e a promessa de cada anúncio batem com a página.
4. Classifica cada anúncio: **vencedor**, **em teste**, **perdedor** ou **quebrado**.
5. Verifica saturação (frequência) e entrega, sem restringir com poucas vendas.
6. Diagnostica o que falta para escalar, numa lista de prioridades.
7. Apresenta a proposta (ação, alvo, motivo com o número, risco e como desfazer) e **para**.
8. Executa só o aprovado, uma mudança por vez, e lê a conta de volta para confirmar.
9. Registra o antes e o depois ([modelo de registro](skills/lumini-otimizacao-de-campanhas/referencias/registro-modelo.md)).

**Prioridades para escalar (nesta ordem):**

| # | Pergunta | O que fazer |
|---|---|---|
| 1 | A medição está correta? | desligar a fonte duplicada de compra |
| 2 | Há mais de um criativo bom? | criar novas ideias a partir do campeão |
| 3 | Existe um formato em vídeo curto? | cortar para 20 a 30 segundos, em vertical |
| 4 | Dá para ganhar mais por venda? | order bump, upsell, brinde |
| 5 | O checkout está bem ajustado? | meios de pagamento e textos |
| 6 | A página passa confiança? | remover prova social sem comprovação e corrigir erros de texto |
| 7 | Há pagamentos pendentes? | recuperar Pix e boleto não pagos |

**Regras para trabalhar com segurança:**

| # | Regra | Por quê |
|---|---|---|
| 1 | No nível aprovar, o agente propõe, você aprova e só então ele executa. No autônomo, ele só age dentro dos limites | alterações afetam a verba |
| 2 | Uma mudança por vez | assim dá para saber o que causou o resultado |
| 3 | Não cortar anúncio com poucos dados | evita matar um anúncio bom cedo demais |
| 4 | Confirmar as vendas na sua plataforma de checkout | a Meta costuma contar compra em duplicidade |
| 5 | Não criar nada na conta por iniciativa própria (campanhas, conversões, públicos) | você controla o que existe na sua conta |
| 6 | Anotar o que mudou, com antes e depois | permite desfazer e aprender |
| 7 | Definir um limite de gasto na própria conta de anúncios | rede de proteção independente do agente |

Os valores de decisão (custo por venda alvo e teto, mínimo de gasto para julgar, aumento máximo de orçamento, intervalo entre mudanças) vêm do seu [arquivo de configuração](config/config.exemplo.md). Os valores de exemplo são **sugestões minhas**, não regras da Meta: ajuste ao seu negócio.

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

**Sem o modo gestor:** com um token só de leitura, a skill analisa e propõe, e você aplica as mudanças no gerenciador.

## Skill 5: Publicação de anúncios

**Quando usar:** para levar o material pronto para dentro da Meta. Frases que acionam: "sobe esse anúncio", "publica", "põe no ar", "cria a campanha com esses criativos". Também é chamada pela rotina quando há criativos novos.

**Depende do nível de autonomia:**

| Nível | O que acontece |
|---|---|
| analista | o agente entrega o material e o passo a passo para você subir |
| aprovar | cria tudo **pausado**, mostra o resumo e espera o seu "pode ativar" |
| autonomo | cria, confere e **ativa sozinho**, dentro dos limites, e relata depois |

**O que ela faz, em ordem:**

1. Lê a configuração e o interruptor.
2. Confere os **limites do dia** (anúncios novos, mudanças, gasto) pelo histórico de atividades da conta.
3. Roda o `preparar.py`: confere a imagem, abre a página de destino e monta o link com UTM.
4. Confere se o **preço da arte** é o do checkout e se a **promessa** bate com a página.
5. Evita duplicados e **nunca edita o campeão**.
6. Cria a mídia, o criativo e o anúncio, **pausado**, com os nomes padronizados.
7. Lê de volta tudo o que criou e confere o status de revisão da Meta.
8. Ativa conforme o nível (com o seu "sim", ou sozinho se tudo estiver dentro dos limites).
9. Registra e relata ([checklist e relatório](skills/lumini-publicacao-de-anuncios/referencias/checklist-e-relatorio.md)).

**O script `preparar.py`:**

```bash
python3 -I scripts/preparar.py --imagem arte.png --formato 4x5 --url https://seu-site.com/oferta \
  --campanha BR_VENDAS_OFERTA-A_01-12 --anuncio AD02_IMG_GANCHO-DINHEIRO_V1
```

Ele sai com código 2 e **bloqueia a publicação** se a imagem tiver o tamanho errado ou a página não abrir. Não sobrescreve UTM que já existam no link.

**Paradas obrigatórias no nível autônomo:** o gasto do dia chegou ao teto; a conta ou a página recebeu restrição; duas reprovações seguidas; custo por venda acima do teto por dias seguidos; o MCP errou 3 vezes; a ação não está na lista de permitidas; dados inconsistentes.

**Se a Meta reprovar:** a skill lê o motivo, corrige **uma vez** o que for claramente o problema e reenvia. Se reprovar de novo, **pausa e relata**. Ela **nunca tenta contornar a revisão** da Meta.

**Exemplos de pedido:**

```
Publique as 3 variações aprovadas no conjunto do campeão, pausadas, e me mostre o resumo.
```
```
Execute a rotina: meça, otimize, crie 2 variações do campeão e publique dentro dos limites.
```

## Fluxo de um dia de trabalho

| Quando | Skill | Pedido |
|---|---|---|
| Manhã | Métricas | "Resultado de ontem por posicionamento." |
| Depois da análise | Otimização | "Proponha otimizações. Não altere nada ainda." |
| Aprovou as otimizações | Otimização | "Aprovado, aplique e me mostre o antes e depois." |
| Quer testar criativos | Variações | "Crie variações do campeão para o que mais vendeu." |
| Aprovou o plano | Variações | "Aprovado, pode gerar as artes e a copy." |
| Vai vender em outro idioma | Banners | "Traduza o banner do checkout para o espanhol." |
| Quer subir os criativos | Publicação | "Publique as variações aprovadas, pausadas, e me mostre o resumo." |
| Rotina diária (nível autônomo) | Todas | "Execute a rotina: meça, otimize, crie variações e publique dentro dos limites." |

## Como adaptar ao seu negócio

Quase tudo se ajusta no [arquivo de configuração](config/config.exemplo.md), sem mexer nas skills:

| Quero mudar | Onde |
|---|---|
| Conta, pixel, moeda, fuso | `lumini-config.md`, seção Conta |
| Plataforma de vendas e como cruzar vendas | `lumini-config.md`, seção Vendas |
| Metas de custo por venda e limites | `lumini-config.md`, seção Metas e limites |
| Regras de pausar e escalar | `lumini-config.md`, seção Regras de otimização |
| Padrão de nomes | `lumini-config.md`, seção Padrão de nomes |
| Cores e fonte das artes | `lumini-config.md`, seção Criativos, ou as variáveis do modelo |
| Ganchos das variações | [`ganchos.md`](skills/lumini-variacoes-de-anuncio/referencias/ganchos.md) |
| Formatos e dimensões de arte | `render.py` (`FORMATOS`) |

## Estrutura do repositório

```
Lumini-Gestor-de-Trafego/
├── README.md
├── CHANGELOG.md
├── config/
│   └── config.exemplo.md
├── docs/
│   └── armadilhas.md
├── exemplos/                      # imagens de exemplo
├── testes/
│   ├── testar.py                  # testes automáticos
│   ├── servidor_falso.py          # imita a API da Meta, sem internet
│   └── prompts-de-teste.md        # pedidos para conferir as skills
└── skills/
    ├── lumini-metricas-meta-ads/
    │   ├── SKILL.md
    │   └── scripts/insights.py
    ├── lumini-variacoes-de-anuncio/
    │   ├── SKILL.md
    │   ├── scripts/render.py
    │   ├── assets/criativo.html
    │   └── referencias/           # ganchos, plano de teste, imagem de base
    ├── lumini-traducao-de-banners/
    │   ├── SKILL.md
    │   ├── scripts/render.py
    │   ├── assets/banner-checkout.html
    │   └── referencias/idiomas.md
    ├── lumini-otimizacao-de-campanhas/
    │   ├── SKILL.md
    │   └── referencias/registro-modelo.md
    └── lumini-publicacao-de-anuncios/
        ├── SKILL.md
        ├── scripts/preparar.py
        └── referencias/checklist-e-relatorio.md
```

## Testes

Os scripts têm testes automáticos que **não precisam de internet nem de token real**. Eles usam um servidor de mentira que imita a Graph API.

```bash
python3 testes/testar.py
```

O que é conferido:

- o token vai no cabeçalho e **nunca na URL**, nem na segunda página de resultados;
- o script só faz `GET`;
- várias páginas de resultado são lidas;
- a compra repetida em 3 tipos não é somada em dobro nem em triplo;
- o script tenta de novo depois de um limite de uso;
- o erro de token inválido explica o que fazer e **não vaza o token**;
- artes e banners saem nas dimensões exatas, com acentos corretos;
- o `preparar.py` bloqueia imagem do tamanho errado e página que não abre, segue redirecionamentos, lê PNG e JPEG, não sobrescreve UTM e recusa endereços que não são http ou https.

Os testes rodaram em Linux com Python 3.12. No Windows e no macOS, rode o comando acima para conferir no seu computador. Se o teste de renderização for pulado, é porque não há navegador instalado.

Para conferir se o **agente** aciona a skill certa e respeita as regras, use os [prompts de teste](testes/prompts-de-teste.md). Veja também as [armadilhas reais](docs/armadilhas.md) de quem gerencia tráfego.

## Problemas comuns

| Problema | O que fazer |
|---|---|
| Erro de autenticação (código 190) | o token expirou ou não tem acesso à conta; gere outro |
| Erro de permissão | o usuário do sistema precisa de acesso à conta e de `ads_read` |
| Resposta vazia | confira a conta, o período e se o usuário do sistema tem acesso a ela |
| A Meta mostra mais vendas que a plataforma | é comum, porque a Meta duplica compras; veja [as armadilhas](docs/armadilhas.md). O script mostra um aviso |
| `python3` não encontrado | instale o Python 3.8 ou mais novo, ou use `python` no Windows |
| Render trava ou não gera imagem | instale o Chromium do Playwright (`npx playwright install chromium`) ou defina `CHROME_PATH` |
| Letras borradas no banner | o agente deve renderizar o molde HTML em PNG; peça para refazer, com `--escala 2` se preciso |
| O agente quer editar a campanha sem você pedir | lembre a regra de pedir aprovação; no modo analista, use um token só com `ads_read` |
| O agente não consegue alterar a campanha | o token precisa de `ads_management` e o usuário do sistema precisa de acesso para gerenciar a conta |
| O agente pede o token no chat | não envie; configure como variável de ambiente ou cofre |
| O agente não publica sozinho | confira `nivel_de_autonomia: autonomo`, o `interruptor: ligado` e se **todos** os limites da seção Autonomia estão preenchidos |
| O `preparar.py` bloqueou o anúncio | veja o motivo no JSON: imagem do tamanho errado ou página de destino que não abre. Corrija e rode de novo |
| Anúncio reprovado pela Meta | a skill corrige uma vez e reenvia; se reprovar de novo, pausa e relata. Leia o motivo na Meta |
| O agente não usa a skill | use as frases dos [prompts de teste](testes/prompts-de-teste.md) e confira se as pastas foram instaladas |

## Perguntas frequentes

**Elas mexem nas minhas campanhas?**
No nível analista, não: o token só lê. No aprovar, só com o seu "sim". No autônomo, o agente age sozinho, mas só dentro dos limites que você definiu.

**O agente sobe anúncios sozinho?**
Sim, no nível **autônomo**, com todos os limites preenchidos. Ele cria pausado, confere tudo, ativa se estiver dentro dos limites e relata depois. No nível aprovar, ele cria pausado e espera o seu "pode ativar". Veja [Skill 5](#skill-5-publicação-de-anúncios).

**Preciso saber programar?**
Não. Você cria o app e o token uma vez, preenche o arquivo de configuração e depois conversa com o agente.

**Preciso criar um app na Meta?**
Sim, o token do usuário do sistema nasce de um app. Veja o [Passo 1](#passo-1-criar-o-app-e-o-token-da-meta).

**O token fica no repositório?**
Não, e nunca deve ficar. Aqui só existe o nome da variável. O arquivo de configuração preenchido também é ignorado pelo Git.

**Funciona fora do Brasil?**
Sim, ajustando a moeda, o idioma e a plataforma de vendas na configuração. O [guia de idiomas](skills/lumini-traducao-de-banners/referencias/idiomas.md) ajuda nos banners.

**Posso usar com outra plataforma além da Meta?**
Estas skills são para Meta Ads.

**Os números de decisão vêm de onde?**
Do seu arquivo de configuração. Os valores de exemplo são sugestões, não regras da Meta.

## Aviso

- Confira sempre os números antes de decidir sobre verba. Agentes de IA podem errar.
- Respeite as políticas de publicidade da Meta e as leis aplicáveis.
- Não há promessa de resultado, de vendas ou de lucro.
- Revise o plano de testes antes de aprovar qualquer gasto.
- No modo gestor, o agente mexe em dinheiro de verdade. No nível autônomo, ele faz isso **sozinho**. Comece com limites baixos, rode antes no nível aprovar e tenha um limite de gasto na própria conta de anúncios.
- A Meta revisa os anúncios e pode restringir contas. O agente não tenta contornar a revisão, e você continua responsável pelo que é publicado.

---

**Lumini Gestor de Tráfego** · Gostou? Deixe uma ⭐ no repositório, compartilhe com quem anuncia e **siga [@lumina_company](https://www.instagram.com/lumina_company/)**.
