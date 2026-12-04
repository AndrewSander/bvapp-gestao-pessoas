# Evidências dos ciclos TDD — cargos corporativos

Os testes foram escritos e executados em RED antes das regras e da interface.
Os ciclos seguintes implementaram somente o comportamento necessário ao RF02018.

| Ciclo | RED e comportamento | GREEN/regressão | Commit |
|---|---|---|---|
| 1 | 11 testes unitários falhavam com `NotImplementedError` no esqueleto de `CargoService`. | Cadastro, status ativo padrão, campos obrigatórios, consulta inexistente e duplicidade passaram. | `da622c0` — `feat: implementa cadastro e validacoes de cargos corporativos [GREEN]` |
| 2 | Listagem, pesquisa, atualização e unicidade na edição ainda estavam sem comportamento. | Lista, pesquisa, atualização de nome/descrição, preservação do próprio nome e rejeição de nome de outro cargo passaram. | `abd17e1` — `feat: implementa pesquisa e atualizacao de cargos [GREEN]` |
| 3 | Alteração de status ainda lançava `NotImplementedError`. | Ativação/inativação passou sem encerrar vínculos. | `b49ace7` — `feat: implementa alteracao de status de cargos [GREEN]` |
| 4 | Consultas de associados e histórico ainda não existiam. | Múltiplos associados, histórico, datas e cargo sem vínculos passaram; suíte unitária de cargos ficou GREEN. | `aa0cd37` — `feat: implementa consulta de vinculacoes e historico de cargos [GREEN]` |
| 5 | As 13 rotas funcionais de cargos retornavam ausência de página. | Listagem, cadastro, pesquisa, detalhes, edição, status, vínculos, histórico e cancelamento passaram. | `57f3d30` — `feat: implementa interface de cargos corporativos [GREEN]` |

## Execuções finais

- [red-unitario-cargos.txt](red-unitario-cargos.txt): 11 testes descobertos, RED real com 12 erros de comportamento não implementado.
- [green-unitario-cargos.txt](green-unitario-cargos.txt): 29 testes unitários (armazenamento, cooperados e cargos), OK.
- [green-funcional-cargos.txt](green-funcional-cargos.txt): 13 testes funcionais, OK.
- [regressao-cooperados-etapa06.txt](regressao-cooperados-etapa06.txt): 14 testes funcionais de cooperados, OK.

Não foi necessária refatoração separada: os componentes compartilhados existentes
foram reutilizados e não houve alteração comportamental pendente que justificasse
um commit `[REFACTOR]`.
