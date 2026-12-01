# Checklist e relatório de publicação

Salve o relatório na **pasta de trabalho do agente** (por exemplo `registros/AAAA-MM-DD-publicacao.md`). **Não publique** estes arquivos: eles têm dados da sua conta.

## Checklist por anúncio (antes de ativar)

- [ ] `preparar.py` saiu com código 0 (imagem nas dimensões certas e página de destino abrindo)
- [ ] O link tem os UTM, com o nome do anúncio em `utm_content`
- [ ] Preço da arte = preço final do checkout
- [ ] Promessa da copy = promessa da página
- [ ] Nome segue o padrão da configuração
- [ ] Não existe anúncio igual (mesmo nome, ou mesma arte e copy)
- [ ] Está dentro de um conjunto existente, ou foi permitido criar campanha
- [ ] Criado **pausado**
- [ ] Lido de volta: nome, status, conjunto, link, texto e imagem conferem
- [ ] Revisão da Meta sem reprovação
- [ ] Orçamento do dia dentro do máximo por anúncio novo
- [ ] Total ativo do dia dentro do teto
- [ ] Dentro do horário de trabalho
- [ ] Medição sem duplicidade pendente

## Modelo de relatório

```
# Publicação — AAAA-MM-DD HH:MM

## Contexto
- Nível de autonomia: aprovar | autonomo
- Interruptor: ligado
- Quem pediu: você | rotina

## Resultado
| # | Anúncio | Onde ficou | Orçamento/dia | Status | Conferências | Observação |
|---|---|---|---|---|---|---|
| 1 | AD02_IMG_GANCHO-DINHEIRO_V1 | conjunto X | 0,00 | ativo | ok | |

## Limites usados hoje
- Anúncios novos: N de M
- Mudanças: N de M
- Gasto previsto no dia: valor de teto

## Ficou pausado (e por quê)
-

## Paradas e alertas
-

## Próximos passos
- Ler os resultados em 24 a 48 horas.
```

## Para que serve
- Mostrar o que o agente fez sozinho, de forma que você confira em um minuto.
- Provar que os limites foram respeitados.
- Ter o histórico para desfazer ou aprender.
