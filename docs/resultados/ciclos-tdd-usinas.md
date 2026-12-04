# Ciclos TDD — RF02015

## RED

- Criados 8 testes unitários para cadastro, validações, unicidade, consulta, atualização, status e preservação de rateios. A execução descobriu 8 testes e apresentou 20 erros `NotImplementedError` nas assinaturas provisórias. Commit `aad2fa1ee017892788158b29846310d7a8f51062`.

## GREEN unitário

- Implementado `UsinaService` com catálogo local de CEPs, validação de potência positiva, campos obrigatórios, unicidade independente de nome/endereço, atualização sem conflito com o próprio registro, alteração de status e consultas somente leitura de rateios/associações. Os 8 testes passaram simultaneamente. Commit `d9334cba7492231e45b80a035c009c6a6b65333d`.

## GREEN funcional

- Implementadas rotas, views e templates para listagem, pesquisa, cadastro, detalhes, edição, status, rateios e associações, com perfis didáticos e CSRF. Os 16 testes funcionais passaram. Foram corrigidos dados de referência da fixture Aurora para manter coerência com o contrato dos cenários. Commit `669ab1e6f466adc1bec2524f0f53b7cafe80d325`.

## Validação final

- Suíte unitária completa: 44 testes aprovados.
- Suíte funcional completa: 51 testes aprovados.
- `manage.py check`: sem problemas.

Não foi necessária refatoração separada. Rateios e associações permanecem somente leitura; nenhuma exclusão ou gerenciamento de rateios foi implementado.
