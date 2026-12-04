# Roteiro de demonstração acadêmica

## 1. Preparar o ambiente

Na raiz do projeto:

```powershell
uv sync
python -m uv run python manage.py check
python -m uv run python manage.py preparar_demo
python -m uv run python manage.py runserver
```

Acessar <http://127.0.0.1:8000/>. Para repetir a demonstração do zero, parar o
servidor e executar `python -m uv run python manage.py preparar_demo --reset`.
O `--reset` substitui somente os seis arquivos JSON demonstrativos.

## 2. Percurso pela interface

1. Na página inicial, apresentar o painel, a barra lateral e o seletor de
   perfil.
2. Como **Administrador**, abrir **Cooperados**, pesquisar Ana Martins,
   consultar detalhes, editar um dado e demonstrar inativação/reativação.
3. Abrir **Cargos corporativos**, consultar Supervisor de Operações e mostrar
   os cooperados associados e o histórico.
4. Abrir **Atribuição de cargos**, localizar Elisa Rocha (sem vínculo ativo),
   atribuir um cargo disponível e mostrar a consulta do vínculo.
5. Abrir **Usinas**, consultar Usina Sol Nascente, visualizar rateios e
   associações e comparar com uma usina sem rateios.
6. Tentar uma operação inválida, como salvar um cadastro sem nome ou usar um
   nome duplicado, e mostrar a mensagem de validação sem perda dos dados.
7. Trocar o perfil para **Financeiro** ou **Técnico** e demonstrar o acesso de
   consulta; usar **Gestor** para demonstrar manutenção de cargos e atribuições.

## 3. Executar os testes

Suíte unitária:

```powershell
python -m uv run python manage.py test core.tests cooperados.tests cooperados.test_atribuicoes cargos_corporativos.tests usinas.tests --verbosity 2
```

Suíte funcional completa:

```powershell
python -m uv run python manage.py test functional_tests --verbosity 2
```

Para demonstrar o navegador, desabilitar o headless antes da suíte funcional:

```powershell
$env:BVAPP_HEADLESS = "0"
python -m uv run python manage.py test functional_tests
$env:BVAPP_HEADLESS = "1"
```

## 4. Evidências de desenvolvimento

Apresentar no histórico os commits RED e GREEN, por exemplo:

```powershell
git log --oneline --decorate -20
```

Em seguida, abrir:

- `docs/resultados/ciclos-tdd-cooperados.md`
- `docs/resultados/ciclos-tdd-cargos.md`
- `docs/resultados/ciclos-tdd-atribuicoes.md`
- `docs/resultados/ciclos-tdd-usinas.md`
- `docs/resultados/refatoracoes.md`
- `docs/resultados/auditoria-tecnica.md`

Destacar a refatoração das validações compartilhadas de CEP, a preservação de
vínculos e os registros de regressão. As execuções finais estão nos arquivos
`validacao-final-*`, `pos-auditoria-*`, `pos-redesign-*` e
`validacao-entrega-*` em `docs/resultados/`.

## 5. Encerramento

Parar o servidor com `Ctrl+C` e registrar que os dados são fictícios, a
autenticação é simulada e a persistência JSON/catálogo local de CEP existem
exclusivamente para fins didáticos.
