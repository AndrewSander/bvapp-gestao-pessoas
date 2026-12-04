# Refatorações — Etapa 09

## `bda4adbd097545cea6ac5d503e808c6b1ac4946f`

`refactor: centraliza validacoes compartilhadas de cep [REFACTOR]`

O catálogo determinístico e a validação do formato de CEP estavam duplicados em `cooperados.services` e `usinas.services`. Foi criado `core/cep.py`, com exceções específicas para formato e ausência no catálogo. Cada domínio continua convertendo essas exceções para suas próprias mensagens, preservando o contrato externo.

Antes da refatoração, os 45 testes unitários estavam aprovados. Depois da refatoração, os mesmos 45 testes e `manage.py check` permaneceram aprovados. Não foram introduzidas camadas abstratas ou dependências novas.

Não foram realizadas outras refatorações artificiais.
