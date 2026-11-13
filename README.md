# BVapp — Cenários de Teste de Gestão de Pessoas

**Aluno:** Andrew Sander Felix de Aragão Pinheiro

**Disciplina:** Verificação, Validação e Testes de Software (VVTS) — IFPB

**Entrega:** especificação documental, sem implementação ou execução de testes.

## Objetivo

Documentar exatamente quatro cenários de teste para os quatro requisitos
funcionais simplificados do BVapp — Gestão de Pessoas. A correspondência é de
um cenário para cada requisito funcional.

Cada cenário reúne, em subfluxos independentes, as diferentes operações e
regras pertencentes ao mesmo requisito. Dessa forma, cadastro, consulta,
atualização, mudanças de status e demais comportamentos relacionados não são
tratados como cenários ou CRUDs separados.

Os arquivos Python contêm somente docstrings com especificações textuais. O
formato segue a organização apresentada no exemplo
[UC001 — Manter produtos](https://raw.githubusercontent.com/maxwellamaral/maxwellamaral.github.io/refs/heads/main/specs/tests/products/UCS001-manter-produtos.py).

## Cenários

| Cenário | Requisito funcional | Conteúdo consolidado |
|---|---|---|
| [CT001 — Gestão de Cooperados](functional_tests/cooperados/ct001_gestao_cooperados.py) | RF001 | Cadastro, consulta, pesquisa, atualização, exclusão lógica e status de cooperados |
| [CT002 — Atribuição de Cargos a Cooperados](functional_tests/cooperados/ct002_atribuicao_cargos_cooperados.py) | RF002 | Atribuição, consulta, substituição e histórico de cargos dos cooperados |
| [CT003 — Gestão de Usinas](functional_tests/usinas/ct003_gestao_usinas.py) | RF003 | Cadastro, consulta, pesquisa, filtragem, atualização, rateios associados e status de usinas |
| [CT004 — Gestão de Cargos Corporativos](functional_tests/cargos_corporativos/ct004_gestao_cargos_corporativos.py) | RF004 | Cadastro, consulta, atualização, associação, histórico e status de cargos corporativos |

## Rastreabilidade

| RF | CT |
|---|---|
| RF001 | CT001 |
| RF002 | CT002 |
| RF003 | CT003 |
| RF004 | CT004 |

## Organização

```text
bvapp_vvts_cenarios_andrew/
├── README.md
├── .gitignore
├── pyproject.toml
├── manage.py
├── config/
├── cooperados/
├── usinas/
├── cargos_corporativos/
└── functional_tests/
    ├── __init__.py
    ├── cooperados/
    │   ├── __init__.py
    │   ├── ct001_gestao_cooperados.py
    │   └── ct002_atribuicao_cargos_cooperados.py
    ├── usinas/
    │   ├── __init__.py
    │   └── ct003_gestao_usinas.py
    └── cargos_corporativos/
        ├── __init__.py
        └── ct004_gestao_cargos_corporativos.py
```

Esta entrega não contém testes executáveis, classes, fixtures, modelos, banco
de dados funcional, views, endpoints ou interfaces. Para avaliar os cenários,
basta consultar este README e as docstrings em `functional_tests/`.
