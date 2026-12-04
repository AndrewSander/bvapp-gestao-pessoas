# Contrato dos dados funcionais

Os testes preparam suas próprias pré-condições escrevendo diretamente arquivos
JSON em `self.json_data_dir`. Eles não usam serviços ou repositórios futuros da
aplicação. Cada arquivo contém uma lista de objetos e é serializado em UTF-8
com `ensure_ascii=False`.

## Arquivos

- `cooperados.json`
- `cargos.json`
- `atribuicoes.json`
- `usinas.json`
- `rateios.json`
- `associacoes.json`

Todos os identificadores são estáveis dentro de um teste. Relacionamentos usam
identificadores, sem duplicar os dados completos das entidades.

## Cooperados

Campos: `id`, `nome`, `data_nascimento`, `nacionalidade`, `estado_civil`,
`cpf`, `rg`, `orgao_expedidor`, `profissao`, `logradouro`, `numero`,
`complemento`, `bairro`, `municipio`, `estado`, `cep`, `cota`, `telefone`,
`email`, `data_ingresso`, `status` e `excluido`.

`status` recebe `ativo` ou `inativo`. `excluido` é booleano e representa a
exclusão lógica independentemente do status.

## Cargos corporativos

Campos: `id`, `nome`, `descricao` e `status`.

O mesmo `cargo_id` pode aparecer em vínculos de cooperados diferentes. Não há
exclusividade global do cargo.

## Atribuições

Campos: `id`, `cooperado_id`, `cargo_id`, `ativo`, `data_atribuicao` e
`data_desatribuicao`.

Um vínculo ativo possui `data_desatribuicao` igual a `null`. A substituição
inativa o vínculo anterior e registra sua data de desatribuição, criando um
novo vínculo ativo.

## Usinas

Campos: `id`, `nome`, `logradouro`, `numero`, `complemento`, `bairro`,
`municipio`, `estado`, `cep`, `potencia_instalada`, `status`, `descricao` e
`data_instalacao`.

## Rateios e associações

Rateios de referência usam `id`, `usina_id` e `descricao`. Associações usam
`id`, `usina_id` e `cooperado_id`. Eles existem apenas para consultas e para
verificar preservação após alterações de status; os testes não especificam
cálculo, distribuição ou gerenciamento externo desses dados.

## Datas

Os arquivos JSON usam `AAAA-MM-DD`. A interface apresenta `DD/MM/AAAA`.

## Isolamento

Antes de cada variação com `subTest`, os seis arquivos são regravados no
diretório temporário. Isso impede que uma tentativa inválida altere a
pré-condição da seguinte.
