# Evidências dos ciclos TDD — cooperados

Os ciclos abaixo foram executados na ordem indicada. Os testes foram mantidos
sem `skip` e os estados RED vieram de comportamentos ainda não implementados.

| Ciclo | Teste escolhido e RED | Implementação e regressão | Commit |
|---|---|---|---|
| 1 | `test_le_como_lista_um_arquivo_json_existente`: `NotImplementedError` em `read_all`. | Leitura UTF-8 com lista vazia para arquivo inexistente. Teste escolhido GREEN. | `c9672b3` — `feat: implementa leitura de arquivos JSON [GREEN]` |
| 2 | `test_escreve_e_recupera_registros`: `NotImplementedError` em `write_all`. | Escrita com diretório criado, LF e `ensure_ascii=False`; leitura anterior continuou GREEN. | `0379845` — `feat: implementa escrita de registros JSON [GREEN]` |
| 3 | `test_substitui_um_registro_sem_perder_os_demais`: `NotImplementedError` em `replace`. | Substituição por ID preservando os demais registros. Os 7 testes de armazenamento passaram. | `c475834` — `feat: preserva registros ao substituir JSON [GREEN]` |
| 4 | `test_cadastra_cooperado_valido_com_opcionais`: serviço ainda lançava `NotImplementedError`. | Cadastro, consulta básica, opcionais, IDs, campos obrigatórios, unicidade, data futura e CEP local. Os testes de cadastro e validação passaram. | `5be2c03` — `feat: implementa cadastro e consulta básica de cooperados [GREEN]` |
| 5 | Consulta, atualização, status e exclusão ainda estavam sem implementação. | Listagem, pesquisa, atualização com preservação do próprio CPF/email, status sem alterar vínculos e exclusão lógica. Os 11 unitários passaram. | `2d5fe92` — `feat: implementa regras de cooperados no serviço [GREEN]` |
| 6 | O teste funcional principal encontrava as rotas inexistentes. | Rotas, views, templates, formulários, perfis, mensagens, vínculos e CSRF. O teste principal e depois os 14 funcionais passaram. | `4c63adc` — `feat: implementa interface de gestão de cooperados [GREEN]` |

## Execuções finais

- [green-unitario-cooperados.txt](green-unitario-cooperados.txt): 18 testes, OK.
- [green-funcional-cooperados.txt](green-funcional-cooperados.txt): 14 testes, OK.

Os testes funcionais não possuem métodos isolados apenas para abrir páginas; a
verificação do título e da rota está incorporada aos testes de cada fluxo.
