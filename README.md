# BVapp — Cenários de Teste de Gestão de Pessoas

**Aluno:** Andrew Sander Felix de Aragão Pinheiro

**Disciplina:** Verificação, Validação e Testes de Software (VVTS) — IFPB

**Etapa atual:** reorganização estrutural, sem implementação ou execução de testes.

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
| [CT001 — Gestão de Cooperados](functional_tests/test_rf02002_manter_cooperados.py) | RF02002 | Cadastro, consulta, pesquisa, atualização, exclusão lógica e status de cooperados |
| [CT002 — Atribuição de Cargos a Cooperados](functional_tests/test_rf02003_atribuir_cargos.py) | RF02003 | Atribuição, consulta, substituição e histórico de cargos dos cooperados |
| [CT003 — Gestão de Usinas](functional_tests/test_rf02015_manter_usinas.py) | RF02015 | Cadastro, consulta, pesquisa, filtragem, atualização, rateios associados e status de usinas |
| [CT004 — Gestão de Cargos Corporativos](functional_tests/test_rf02018_manter_cargos.py) | RF02018 | Cadastro, consulta, atualização, associação, histórico e status de cargos corporativos |

## Rastreabilidade

| RF | CT |
|---|---|
| RF02002 | CT001 |
| RF02003 | CT002 |
| RF02015 | CT003 |
| RF02018 | CT004 |

## Organização

```text
bvapp-gestao-pessoas/
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── functional_tests/
│   ├── __init__.py
│   ├── test_rf02002_manter_cooperados.py
│   ├── test_rf02003_atribuir_cargos.py
│   ├── test_rf02015_manter_usinas.py
│   └── test_rf02018_manter_cargos.py
├── cooperados/
│   ├── __init__.py
│   ├── apps.py
│   └── tests.py
├── usinas/
│   ├── __init__.py
│   ├── apps.py
│   └── tests.py
├── cargos_corporativos/
│   ├── __init__.py
│   ├── apps.py
│   └── tests.py
├── .editorconfig
├── .gitignore
├── manage.py
├── pyproject.toml
└── README.md
```

Esta entrega não contém testes executáveis, classes, fixtures, modelos, banco
de dados funcional, views, endpoints ou interfaces. Para avaliar os cenários,
basta consultar este README e as docstrings em `functional_tests/`.
