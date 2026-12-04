# Contrato da interface funcional

Este documento define o contrato mínimo assumido pelos testes Selenium antes
da implementação. Títulos, mensagens e identificadores são decisões da
aplicação acadêmica, não textos normativos do BVapp original.

## Perfis didáticos

Os testes selecionam o perfil por meio do cookie `bvapp_perfil`, com um dos
valores:

- `administrador`
- `gestor`
- `financeiro`
- `tecnico`
- `cooperado`

Essa é apenas uma simulação acadêmica, sem autenticação real. A aplicação
futura deverá validar o perfil no backend em toda operação protegida; ocultar
um botão não será suficiente. Cada teste limpa cookies, `localStorage` e
`sessionStorage` antes de selecionar o perfil.

## Rotas

| Operação | Rota |
|---|---|
| Listar cooperados | `/cooperados/` |
| Cadastrar cooperado | `/cooperados/novo/` |
| Detalhar cooperado | `/cooperados/<id>/` |
| Editar cooperado | `/cooperados/<id>/editar/` |
| Excluir cooperado | `/cooperados/<id>/excluir/` |
| Alterar status do cooperado | `/cooperados/<id>/status/` |
| Listar atribuições | `/atribuicoes/` |
| Cargos de um cooperado | `/atribuicoes/<cooperado_id>/` |
| Atribuir cargo | `/atribuicoes/<cooperado_id>/novo/` |
| Substituir cargo | `/atribuicoes/<cooperado_id>/substituir/` |
| Listar usinas | `/usinas/` |
| Cadastrar usina | `/usinas/nova/` |
| Detalhar usina | `/usinas/<id>/` |
| Editar usina | `/usinas/<id>/editar/` |
| Alterar status da usina | `/usinas/<id>/status/` |
| Rateios da usina | `/usinas/<id>/rateios/` |
| Associações da usina | `/usinas/<id>/associacoes/` |
| Listar cargos | `/cargos/` |
| Cadastrar cargo | `/cargos/novo/` |
| Detalhar cargo | `/cargos/<id>/` |
| Editar cargo | `/cargos/<id>/editar/` |
| Alterar status do cargo | `/cargos/<id>/status/` |
| Histórico do cargo | `/cargos/<id>/historico/` |

Uma tentativa sem autorização deve apresentar uma página com o título
`Acesso negado`, mesmo quando a rota for acessada diretamente.

## Localizadores compartilhados

| Elemento | Localizador |
|---|---|
| Título da página | `h1` |
| Campo de pesquisa | `name="pesquisa"` |
| Pesquisar | `id="pesquisar"` |
| Salvar | `id="salvar"` |
| Cancelar | `id="cancelar"` |
| Confirmar | `id="confirmar"` |
| Mensagem observável | `data-testid="mensagem"` |
| Linha de resultado | `data-testid="registro" data-id="<id>"` |
| Ação de detalhe | `data-testid="detalhes" data-id="<id>"` |
| Ação de edição | `data-testid="editar" data-id="<id>"` |
| Ação de exclusão | `data-testid="excluir" data-id="<id>"` |
| Ação de ativação | `data-testid="ativar" data-id="<id>"` |
| Ação de inativação | `data-testid="inativar" data-id="<id>"` |

Botões de cadastro usam `cadastrar-cooperado`, `cadastrar-usina` e
`cadastrar-cargo`. A atribuição usa `atribuir-cargo`; a substituição usa
`substituir-cargo`; consultas complementares usam `cargos-atribuidos`,
`historico-atribuicoes`, `rateios-associados` e `associacoes`.

## Campos

Campos compartilhados usam os nomes `nome`, `logradouro`, `numero`,
`complemento`, `bairro`, `municipio`, `estado`, `cep` e `status`.

Cooperados acrescentam `data_nascimento`, `nacionalidade`, `estado_civil`,
`cpf`, `rg`, `orgao_expedidor`, `profissao`, `cota`, `telefone`, `email` e
`data_ingresso`.

Usinas acrescentam `potencia_instalada`, `descricao` e `data_instalacao`.
Cargos usam `nome` e `descricao`. Atribuições usam seletores pesquisáveis
`cargo` e `novo_cargo`.

Datas são submetidas no formato ISO e apresentadas como `DD/MM/AAAA`.

## Mensagens

As mensagens literais previstas nos cenários são exibidas no elemento
`data-testid="mensagem"`. Erros de campo também usam esse elemento e mantêm o
formulário aberto. Resultados vazios não devem renderizar linhas de registro.

## CEP

A validação futura será local e determinística. O catálogo acadêmico aceita
`58000-000`, `58322-000`, `58280-000` e `58700-000`. `99999-999` é formatado,
mas inexistente; entradas como `5800-00` têm formato inválido. Nenhuma chamada
ao ViaCEP ou a outro serviço externo será realizada.
