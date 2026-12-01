# Configuração do Lumini Gestor de Tráfego

Copie este arquivo, preencha com os dados da **sua** conta e salve como `lumini-config.md`. Depois deixe-o num destes lugares (o agente procura nesta ordem):

1. no caminho da variável de ambiente `LUMINI_CONFIG`;
2. como `lumini-config.md` na pasta de trabalho do agente;
3. em `~/.lumini/config.md` (no Windows, `%USERPROFILE%\.lumini\config.md`).

> **Não coloque o token da Meta aqui.** Ele fica no cofre do agente ou em variável de ambiente (`META_SYSTEM_USER_TOKEN`).
> **Não publique este arquivo preenchido.** O `.gitignore` deste repositório já ignora `config/config.md` e `lumini-config.md`.

As skills leem este arquivo antes de agir. Se algum campo obrigatório estiver vazio, o agente pergunta e oferece salvar a resposta aqui.

---

## Conta

- conta_de_anuncios: act_000000000000
- pixel_id: 000000000000
- moeda: BRL
- fuso_horario: America/Sao_Paulo

## Vendas

- plataforma_de_vendas: (por exemplo Hotmart, Kiwify, Eduzz ou Cakto)
- preco_final_no_checkout: 0,00   # o valor que o cliente paga de verdade, com taxas
- liquido_por_venda: 0,00   # o que sobra para você depois das taxas
- como_cruzar_vendas: utm_content = nome do anúncio   # como ligar a venda ao anúncio

## Metas e limites

- custo_por_venda_alvo: 0,00
- custo_por_venda_teto: 0,00   # acima disso o anúncio é candidato a pausar
- limite_de_gasto_diario: 0,00   # configure também na própria conta de anúncios
- minimo_de_gasto_para_julgar: 3x o custo por venda alvo   # sugestão

## Atribuição

- janela_de_atribuicao: 7d_click,1d_view   # o padrão da Meta. Use a mesma ao comparar períodos

## Regras de otimização (valores sugeridos: ajuste ao seu negócio)

- aumento_maximo_de_orcamento_por_passo: 20%
- intervalo_minimo_entre_mudancas: 48 horas
- pausar_quando: gastou o mínimo para julgar e teve zero vendas, ou o custo por venda passou do teto
- escalar_quando: custo por venda abaixo do alvo, com pelo menos 3 vendas confirmadas na plataforma
- exige_aprovacao_sempre: pausar, ativar, mudar orçamento, duplicar e criar

## Publicação

- pagina_do_facebook: (nome ou ID da página que aparece no anúncio)
- perfil_do_instagram: (opcional)
- pagina_de_destino: https://seu-site.com/oferta   # para onde o anúncio leva
- evento_de_conversao: Purchase

## Autonomia

Aqui você decide **quanto o agente faz sozinho**. O padrão é pedir o seu "sim" para tudo que mexe em verba.

- nivel_de_autonomia: aprovar   # analista = só analisa e propõe | aprovar = executa o que você aprovar | autonomo = age sozinho dentro dos limites abaixo
- interruptor: ligado   # "desligado" derruba qualquer nível para analista, na hora

### Limites do nível autônomo (TODOS obrigatórios; se faltar algum, o agente volta para "aprovar")

Comece com valores **baixos**. Eles são seus, ajuste conforme ganhar confiança.

- teto_de_gasto_diario_total: 0,00
- orcamento_maximo_por_anuncio_novo_por_dia: 0,00
- maximo_de_anuncios_novos_por_dia: 3
- maximo_de_mudancas_por_dia: 3
- pode_publicar_anuncios_novos: sim
- pode_ativar_anuncios_novos: sim
- pode_criar_campanhas: nao
- pode_pausar: sim
- pode_alterar_orcamento: sim
- pode_duplicar: sim
- nunca_mexer_em: (nome da campanha ou do anúncio campeão, se quiser protegê-lo)
- horario_de_trabalho: 08:00-20:00   # fuso da conta. Fora disso o agente só analisa
- parar_se_custo_por_venda_acima_do_teto_por_dias: 3
- relatorio: ao final de cada execução, no chat do agente

> Configure também um **limite de gasto na própria conta de anúncios**, na Meta. É a rede de proteção que não depende do agente.

## Padrão de nomes (opcional)

Separe as partes com `_`. Exemplos genéricos:

- campanha: PAIS_OBJETIVO_OFERTA_DATA   # ex.: BR_VENDAS_OFERTA-A_01-12
- conjunto: PUBLICO_IDADE_POSICIONAMENTO   # ex.: ABERTO_22+_AUTO
- anuncio: ADNN_FORMATO_ANGULO_VN   # ex.: AD02_IMG_GANCHO-DINHEIRO_V1

## Criativos (opcional)

- como_gerar_imagens: assinatura do Gemini conectada ao agente   # ou API do Gemini (chave no cofre: GEMINI_API_KEY)
- cores_da_marca: fundo #0F172A, destaque #3B82F6, apoio #22C55E
- fonte: Segoe UI
