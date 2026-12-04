# BVapp — Cenários de Teste de Gestão de Pessoas

**Aluno:** Andrew Sander Felix de Aragão Pinheiro

**Disciplina:** Verificação, Validação e Testes de Software (VVTS) — IFPB

**Etapa atual:** revisão documental dos cenários, sem implementação ou execução
de testes.

## Objetivo

Documentar exatamente quatro cenários de teste para os quatro requisitos
funcionais simplificados do BVapp — Gestão de Pessoas. A correspondência é de
um cenário para cada requisito funcional.

Cada cenário reúne, em subfluxos independentes, as diferentes operações e
regras pertencentes ao mesmo requisito. Dessa forma, cadastro, consulta,
atualização, mudanças de status e demais comportamentos relacionados não são
tratados como cenários ou CRUDs separados.

Em cada arquivo Python, somente o cabeçalho permanece em uma docstring. O fluxo
principal, os fluxos alternativos, as exceções, as regras de negócio e os dados
esperados são especificados em comentários, preparando a inclusão posterior do
código de automação. O formato segue o exemplo
[UC001 — Manter produtos](https://raw.githubusercontent.com/maxwellamaral/maxwellamaral.github.io/refs/heads/main/specs/tests/products/UCS001-manter-produtos.py),
a [Aula 06B](https://maxwellamaral.github.io/aula-eng-testes/docs/06b-automacao-testes-funcionais/)
e o [laboratório](https://maxwellamaral.github.io/aula-eng-testes/docs/06b-automacao-testes-funcionais/laboratorio.html)
do professor Maxwell Amaral. Os títulos de páginas, rótulos de botões e
mensagens literais são decisões de interface da aplicação didática, não textos
normativos do BVapp original.

## Cenários

| Cenário | Requisito funcional | Conteúdo consolidado |
|---|---|---|
| [UC001 — Manter cooperados](functional_tests/test_rf02002_manter_cooperados.py) | RF02002 | Cadastro, consulta, pesquisa, atualização, exclusão lógica e status de cooperados |
| [UC002 — Atribuir cargos a cooperados](functional_tests/test_rf02003_atribuir_cargos.py) | RF02003 | Atribuição, consulta, substituição e histórico de cargos dos cooperados |
| [UC003 — Manter usinas](functional_tests/test_rf02015_manter_usinas.py) | RF02015 | Cadastro, consulta, pesquisa, atualização, rateios associados e status de usinas |
| [UC004 — Manter cargos corporativos](functional_tests/test_rf02018_manter_cargos.py) | RF02018 | Cadastro, consulta, atualização, associação, histórico e status de cargos corporativos |

## Rastreabilidade

| RF | UC |
|---|---|
| RF02002 | UC001 |
| RF02003 | UC002 |
| RF02015 | UC003 |
| RF02018 | UC004 |

## Simplificação didática para CEP

Os cenários adotam uma validação determinística de CEP para que os testes e a
apresentação não dependam do ViaCEP nem de outro serviço externo. A futura
implementação deverá validar o formato `NNNNN-NNN` e consultar um catálogo local
de CEPs de referência. Uma sequência com oito dígitos não será considerada
automaticamente existente. Nesta etapa, essa estratégia está apenas
especificada; nenhuma validação foi implementada.

## Ambiente de desenvolvimento

### Pré-requisitos

- Python 3.11 ou superior.
- [uv](https://docs.astral.sh/uv/) para criar o ambiente e instalar as
  dependências.
- Google Chrome. O Selenium Manager é utilizado para localizar e gerenciar o
  driver compatível.

Caso `uv` ainda não esteja disponível no Windows, ele pode ser instalado no
escopo do usuário e conferido com:

```powershell
python -m pip install --user uv
uv --version
```

Se o diretório de scripts do Python ainda não estiver no `PATH` da sessão,
`python -m uv` pode substituir `uv` nos comandos abaixo.

### Instalação e verificações

```powershell
uv sync
uv run python manage.py check
```

O futuro servidor local será iniciado com:

```powershell
uv run python manage.py runserver
```

Ainda não existem páginas ou rotas de negócio; esse comando apenas confirma a
infraestrutura Django nesta etapa.

### Testes

Os futuros testes funcionais serão executados com:

```powershell
uv run python manage.py test functional_tests
```

A suíte completa será executada com:

```powershell
uv run python manage.py test
```

O navegador usa modo headless por padrão. Para acompanhar a execução com a
interface gráfica, defina a variável antes de iniciar os testes:

```powershell
$env:BVAPP_HEADLESS = "0"
uv run python manage.py test functional_tests
```

Para restaurar explicitamente o modo headless:

```powershell
$env:BVAPP_HEADLESS = "1"
```

O tempo padrão das esperas explícitas é de 10 segundos e pode ser alterado por
`BVAPP_SELENIUM_TIMEOUT`. O caminho padrão dos futuros arquivos JSON pode ser
configurado por `BVAPP_JSON_DATA_DIR`; durante testes funcionais, a classe-base
substitui esse caminho por um diretório temporário exclusivo para cada teste.

Os quatro cenários ainda aguardam automação. Nenhuma funcionalidade de negócio,
persistência JSON ou teste de requisito foi implementado.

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
│   ├── base.py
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
├── static/
│   └── .gitkeep
├── templates/
│   └── .gitkeep
├── .editorconfig
├── .gitignore
├── manage.py
├── pyproject.toml
├── uv.lock
└── README.md
```

Esta entrega contém apenas a infraestrutura executável de testes, sem testes de
requisito, modelos de negócio, views, endpoints ou interfaces. Para avaliar os
cenários, basta consultar este README e as especificações em
`functional_tests/`.
