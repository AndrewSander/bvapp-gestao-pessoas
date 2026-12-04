# Ciclos TDD — RF02003

## RED

- Testes unitários de `cooperados.test_atribuicoes`: 6 testes descobertos; 8 erros `NotImplementedError` nas assinaturas provisórias. Commit `27f4effd375efe632b9825916b6d85624a172f85`.

## GREEN unitário

- Implementado `AtribuicaoService` para validar cooperado e cargo, criar vínculos, consultar histórico, rejeitar repetição, substituir vínculo ativo com data de desatribuição e permitir o mesmo cargo para cooperados distintos. Os 6 testes passaram. Commit `1f830ebb9890f45a47e7829a868911ae572c1c92`.
- Adicionado teste para impedir uma nova atribuição direta enquanto o cooperado já possui qualquer vínculo ativo. O teste foi observado em RED antes da implementação e passou após a alteração. Commit de teste `ed82cc7b` e commit GREEN `d9ec2d09776c3e5be4b7d0ab3338a6aeedb90d27`; a suíte unitária passou com 7 testes.

## GREEN funcional

- Implementadas as rotas, views e templates de consulta, atribuição, substituição, histórico, cancelamento e mensagens de erro, com permissões de Administrador e Gestor. Os 8 testes funcionais passaram. Commit `a8c8a171ea9c4dffd63ba4a4d77418c7770896ce`.

## Regressão

- Os 27 testes funcionais de cooperados e cargos corporativos passaram.
- A suíte combinada dos três requisitos executou 36 testes unitários com sucesso após a cobertura adicional.

Não foi necessária uma refatoração separada; a implementação reutiliza `JsonStorage` e os serviços existentes.
