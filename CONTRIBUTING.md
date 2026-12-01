# Como contribuir com o todofind

Obrigado pelo interesse! Toda contribuição é bem-vinda: código, testes, documentação ou ideias.

## Primeiros passos

1. Escolha uma issue com o label [`good first issue`](https://github.com/Hazard14000/todofind/labels/good%20first%20issue) e comente que vai trabalhar nela.
2. Faça um fork do repositório e clone o seu fork.
3. Prepare o ambiente:

   ```bash
   python -m venv .venv
   source .venv/bin/activate   # no Windows: .venv\Scripts\activate
   pip install -e . pytest
   ```

4. Crie um branch: `git checkout -b minha-melhoria`.
5. Faça a mudança e adicione testes em `tests/`.
6. Rode os testes: `pytest`.
7. Abra um Pull Request explicando o que mudou e qual issue resolve (ex.: `Resolve #3`).

## Regras do projeto

- O todofind não tem dependências externas: use só a biblioteca padrão do Python.
- Suporte a Python 3.9 ou mais novo.
- Mantenha os PRs pequenos e focados em uma coisa.
- Toda funcionalidade nova precisa de teste.

## Dúvidas

Abra uma issue ou comente na issue em que estiver trabalhando. Responderemos o quanto antes.
