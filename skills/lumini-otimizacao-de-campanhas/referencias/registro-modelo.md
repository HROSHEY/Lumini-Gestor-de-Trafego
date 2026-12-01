# Registro de mudanças (modelo)

Salve um arquivo por dia na **pasta de trabalho do agente** (por exemplo `registros/AAAA-MM-DD.md`). **Não publique** estes registros: eles têm dados da sua conta.

```
# Registro de otimização — AAAA-MM-DD HH:MM

## Contexto
- Período analisado:
- Fonte das vendas: (plataforma de checkout)
- Medição conferida: sim / não (observação)

## Mudanças aplicadas (aprovadas pelo usuário)
| # | Hora | Ação | Alvo | Antes | Depois | Motivo |
|---|---|---|---|---|---|---|
| 1 |  | pausar | AD03_VID_C | ativo | pausado | gastou X, 0 vendas |

## Não alterado
-

## Conferência após aplicar
- Leitura da conta de volta: (confirmou? sim / não)

## Próxima medição
- Quando:
- O que olhar:
```

## Para que serve
- Desfazer uma mudança com segurança (o "antes" está anotado).
- Aprender o que funcionou, comparando o antes e o depois.
- Evitar mudar demais: o histórico mostra a última mudança e respeita o intervalo mínimo.
