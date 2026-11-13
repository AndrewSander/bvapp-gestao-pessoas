# BVapp — Cenários de Teste de Gestão de Pessoas

**Aluno:** Andrew Sander Felix de Aragão Pinheiro  
**Disciplina:** Verificação e Validação de Testes de Software (VVTS) — IFPB  
**Entrega:** especificação documental, sem implementação ou execução de testes.

## Objetivo

Documentar 10 cenários de teste para os quatro requisitos funcionais
simplificados do BVapp — Gestão de Pessoas. Cada arquivo Python contém apenas
uma docstring com a especificação textual do cenário: objetivo, requisito,
ator, pré-condições, dados, fluxos, regras de negócio e resultados esperados.

O formato segue a organização apresentada no exemplo
[UC001 — Manter produtos](https://raw.githubusercontent.com/maxwellamaral/maxwellamaral.github.io/refs/heads/main/specs/tests/products/UCS001-manter-produtos.py).

Os cenários de manutenção agrupam operações comuns de uma mesma entidade. Os
demais cenários destacam mudanças de status, regras de atribuição ou consultas
relevantes, sem tratá-las como novos CRUDs independentes.

## Índice de cenários

| Cenário | Requisito | Conteúdo |
|---|---|---|
| [CT001](functional_tests/cooperados/ct001_manutencao_cooperados_crud.py) | RF001 | Manutenção de cooperados: criar, consultar, atualizar e excluir logicamente |
| [CT002](functional_tests/cooperados/ct002_status_cooperado.py) | RF001 | Ativação e inativação de cooperados |
| [CT003](functional_tests/cooperados/ct003_atribuicao_cargos_cooperado.py) | RF002 | Atribuição, substituição e consulta de cargos de cooperados |
| [CT004](functional_tests/usinas/ct004_gestao_usinas.py) | RF003 | Manutenção de usinas: cadastrar, consultar e atualizar |
| [CT005](functional_tests/usinas/ct005_consulta_usinas.py) | RF003 | Pesquisa e filtragem de usinas |
| [CT006](functional_tests/usinas/ct006_consulta_rateios_usina.py) | RF003 | Consulta de rateios associados a uma usina |
| [CT007](functional_tests/usinas/ct007_status_usina.py) | RF003 | Ativação e inativação de usinas |
| [CT008](functional_tests/cargos_corporativos/ct008_gestao_cargos_corporativos.py) | RF004 | Manutenção de cargos corporativos: cadastrar, consultar e atualizar |
| [CT009](functional_tests/cargos_corporativos/ct009_historico_atribuicoes_cargos.py) | RF004 | Consulta do cargo associado e histórico de atribuições |
| [CT010](functional_tests/cargos_corporativos/ct010_status_cargo.py) | RF004 | Ativação e inativação de cargos corporativos |

## Rastreabilidade

| Requisito funcional | Escopo | Cenários |
|---|---|---|
| RF001 — Gestão de cooperados | Cadastro, consulta, atualização, exclusão lógica e status | CT001, CT002 |
| RF002 — Atribuição de cargos a cooperados | Atribuição, substituição, consulta e histórico | CT003 |
| RF003 — Gestão de usinas | Manutenção, pesquisa, rateios associados e status | CT004, CT005, CT006, CT007 |
| RF004 — Gestão de cargos corporativos | Manutenção, associação, histórico e status | CT008, CT009, CT010 |

## Organização

```text
bvapp_vvts_cenarios_andrew/
├── manage.py
├── pyproject.toml
├── config/
├── cooperados/
├── usinas/
├── cargos_corporativos/
└── functional_tests/            # 10 especificações em docstrings Python
    ├── cooperados/               # CT001–CT003
    ├── usinas/                   # CT004–CT007
    └── cargos_corporativos/      # CT008–CT010
```

Esta entrega não contém testes executáveis, classes, fixtures, modelos, banco
de dados funcional, views, endpoints ou interfaces. Para avaliar os cenários,
basta consultar este README e as docstrings em `functional_tests/`.
