# BVapp — Gestão de Pessoas

Projeto acadêmico da disciplina Verificação, Validação e Testes de Software
(VVTS) do IFPB.

**Autor:** Andrew Sander Felix de Aragão Pinheiro

O mini sistema implementa os quatro requisitos de Gestão de Pessoas com
persistência em arquivos JSON, interface Django Templates e automação funcional
com Selenium. A autenticação é uma simulação didática por perfil.

## Escopo

| Requisito | Implementação | Testes funcionais |
|---|---|---:|
| RF02002 — Gestão de cooperados | Cadastro, pesquisa, edição, status e exclusão lógica | 14 |
| RF02003 — Atribuição de cargos | Atribuição, substituição e histórico | 8 |
| RF02015 — Gestão de usinas | Cadastro, pesquisa, edição, status e consultas de rateios | 16 |
| RF02018 — Gestão de cargos corporativos | Cadastro, pesquisa, edição, status e vínculos | 13 |

## Tecnologias

- Python 3.11 ou superior (ambiente validado com Python 3.14).
- Django 5.2.
- Selenium WebDriver.
- `unittest` e infraestrutura de testes do Django.
- `uv` para ambiente e dependências.
- Django Templates, HTML e CSS local.
- Persistência em arquivos JSON, sem banco relacional para as entidades.

## Instalação e execução

Pré-requisitos: Python, `uv` e Google Chrome. O Selenium Manager localiza o
driver do Chrome durante os testes.

```powershell
uv sync
python -m uv run python manage.py check
python -m uv run python manage.py preparar_demo
python -m uv run python manage.py runserver
```

Abra <http://127.0.0.1:8000/>. O comando `preparar_demo` cria oito cooperados,
cinco cargos, cinco atribuições, quatro usinas, três rateios e três associações
fictícias no diretório definido por `BVAPP_JSON_DATA_DIR` (por padrão, `data/`).
Ele não sobrescreve arquivos existentes. Para substituir somente os seis
arquivos demonstrativos, use explicitamente:

```powershell
python -m uv run python manage.py preparar_demo --reset
```

Os dados são exclusivamente fictícios e não são utilizados pelos testes, que
preparam seus próprios diretórios temporários.

## Testes

Todos os testes unitários:

```powershell
python -m uv run python manage.py test core.tests cooperados.tests cooperados.test_atribuicoes cargos_corporativos.tests usinas.tests --verbosity 2
```

Todos os testes funcionais:

```powershell
python -m uv run python manage.py test functional_tests --verbosity 2
```

Um requisito específico:

```powershell
python -m uv run python manage.py test functional_tests.test_rf02002_manter_cooperados --verbosity 2
```

Um teste individual:

```powershell
python -m uv run python manage.py test functional_tests.test_rf02002_manter_cooperados.ManterCooperadosTest.test_cadastrar_cooperado_com_todos_os_campos --verbosity 2
```

O Selenium executa em modo headless por padrão. Para acompanhar o navegador:

```powershell
$env:BVAPP_HEADLESS = "0"
python -m uv run python manage.py test functional_tests
```

Para retornar ao modo headless, use `$env:BVAPP_HEADLESS = "1"`. O tempo das
esperas explícitas pode ser ajustado com `BVAPP_SELENIUM_TIMEOUT`.

## Rastreabilidade e testes

| Requisito | Cenário e teste funcional | Testes unitários | Métodos unitários |
|---|---|---|---:|
| RF02002 | `functional_tests/test_rf02002_manter_cooperados.py` | `cooperados/tests.py` | 11 |
| RF02003 | `functional_tests/test_rf02003_atribuir_cargos.py` | `cooperados/test_atribuicoes.py` | 7 |
| RF02015 | `functional_tests/test_rf02015_manter_usinas.py` | `usinas/tests.py` | 8 |
| RF02018 | `functional_tests/test_rf02018_manter_cargos.py` | `cargos_corporativos/tests.py` | 11 |
| Armazenamento | — | `core/tests.py` | 8 |

Os 45 métodos unitários e 51 métodos funcionais estão aprovados. Algumas
variações independentes são agrupadas com `subTest()` e não representam novos
métodos. Os testes funcionais exercitam as páginas reais pelo Selenium; os
testes unitários isolam serviços e armazenamento JSON.

## TDD e evidências

O desenvolvimento seguiu RED (teste falhando), GREEN (implementação mínima),
REFACTOR (melhoria estrutural) e regressões. O histórico contém, por exemplo,
`test: adiciona testes unitarios de gestao de usinas [RED]`, commits `feat: ...
[GREEN]` e commits `refactor: ... [REFACTOR]`. Algumas interfaces foram
agrupadas por requisito, portanto não houve um commit para cada teste
individual.

As principais evidências estão em [`docs/resultados/`](docs/resultados/),
incluindo ciclos TDD, auditoria técnica, regressões e validações pós-redesign.

## Estrutura resumida

```text
bvapp-gestao-pessoas/
├── config/                         # configuração, URLs e painel inicial
├── core/                           # armazenamento JSON e catálogo de CEP
├── cooperados/                     # cooperados e atribuições
├── cargos_corporativos/            # serviços e telas de cargos
├── usinas/                         # serviços e telas de usinas
├── functional_tests/               # base, fixtures e Selenium
├── templates/                      # layout e páginas HTML
├── static/css/app.css              # identidade visual local
├── docs/                           # contratos, roteiro e evidências
├── manage.py
├── pyproject.toml
└── uv.lock
```

## Limitações acadêmicas

- O seletor de perfil é uma simulação de permissões, não autenticação real.
- A persistência JSON é adequada ao exercício, não a um ambiente de produção.
- A validação de CEP usa um catálogo local limitado e determinístico.
- Rateios e associações são consultados, sem cálculo ou gerenciamento externo.
- Não foram implementadas funcionalidades fora dos quatro requisitos.

## Créditos e contexto

Os cenários seguem o modelo de especificação funcional utilizado nas aulas de
VVTS. O projeto é uma entrega acadêmica e não deve ser tratado como sistema
pronto para produção.
