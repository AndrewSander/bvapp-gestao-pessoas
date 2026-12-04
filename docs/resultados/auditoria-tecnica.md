# Auditoria técnica — Etapa 09

## Estado inicial e resultados

- Git iniciou limpo, com identidade `Andrew Sander <andrewsanderf@gmail.com>` preservada.
- Execução inicial: 44 testes unitários e 51 testes funcionais aprovados.
- Após a correção legítima de armazenamento, a suíte unitária passou a ter 45 testes; a suíte funcional permaneceu com 51 aprovados.
- Os testes funcionais usam Selenium pelo navegador real, `WebDriverWait`, diretórios JSON temporários por teste e limpeza no `tearDown`.
- Não foram encontrados `time.sleep`, `skip`, chamadas diretas a serviços nos testes funcionais ou asserções sem verificação de resultado.

## Cobertura e qualidade

Os quatro cenários possuem correspondência direta entre comentários e métodos, com fluxos principais, alternativas, exceções e regras de negócio identificados. As preparações JSON são independentes e os perfis são verificados pela interface. Os testes unitários isolam cada serviço em diretórios temporários e cobrem resultados positivos, rejeições e preservação de registros.

Os testes de serviço são testes unitários de componente: exercitam o serviço junto ao adaptador `JsonStorage`, mas sem Django, navegador ou banco relacional. Isso é adequado ao contrato da aplicação, embora não seja um teste puramente funcional de uma única função.

## Requisitos e contratos

Foram conferidos exclusão lógica, unicidades, CEP determinístico, potência positiva, histórico de vínculos, um vínculo ativo por cooperado, atribuição do mesmo cargo a cooperados distintos, permissões e preservação de rateios/associações. Não foram encontradas restrições indevidas ou operações fora do escopo.

## Fixture `USINA_AURORA`

O diff do commit `669ab1e6f466adc1bec2524f0f53b7cafe80d325` mostra a alteração de endereço, potência, descrição e data. A alteração foi legítima: os testes do cenário já exigiam `Rua das Acácias, 120`, `75,5 kW`, `Unidade solar de referência` e `15/03/2024`, enquanto a fixture anterior continha valores incompatíveis. A correção alinhou os dados de referência ao contrato dos testes; não alterou regra de negócio.

## Histórico TDD

Os hashes documentados em `docs/resultados/` existem no histórico. Os RED de usinas e atribuições precedem suas implementações GREEN. A orientação de granularidade funcional não foi totalmente cumprida nas etapas anteriores: as interfaces de alguns requisitos foram agrupadas em um commit GREEN por requisito. Essa divergência foi preservada e não foi simulada retroativamente.

## Defeito corrigido

`JsonStorage.replace` declarava aceitar IDs numéricos ou textuais, mas comparava os valores com igualdade estrita. Foi adicionado teste RED (`82af3042e99d97cb7c0d95864c22dff11130178d`) e aplicada a correção mínima (`be3bf0bf84d857b0ac996bb1801a862359fb4a54`).

## Limitações remanescentes

- A autenticação continua sendo uma simulação por cookie, conforme o escopo acadêmico.
- A validação de CEP usa catálogo local limitado, não uma base nacional.
- Rateios e associações são somente consultados; não há gerenciamento ou cálculo deles.
- Os logs do servidor podem exibir mensagens ocasionais de `Broken pipe` durante o encerramento do navegador; não causaram falhas nos testes.
