# CI/CD — GitHub Actions

> 🔴 Sênior — Pipeline CI/CD completo: testes em matrix Python + deploy automático no Render

## Diagrama

```mermaid
flowchart TD
    A([git push main]) --> B[Trigger CI workflow]
    B --> C[Matrix: Python 3.11 + 3.12]
    C --> D[checkout + setup-python]
    D --> E[pip install -r requirements.txt]
    E --> F[pytest tests/]
    F --> G{Testes passaram?}
    G -->|Não| H[❌ Block merge]
    G -->|Sim| I[Check app starts]
    I --> J[Trigger CD workflow]
    J --> K[POST Render Deploy Hook]
    K --> L[✅ Deploy em produção]
```

## Tecnologias

- GitHub Actions
- Python 3.11/3.12
- pytest
- FastAPI
- Render (deploy)

## Como usar

Configure `RENDER_DEPLOY_HOOK` em Settings → Secrets para ativar o CD.

## Estrutura

```
cicd-github-actions/
├── app.py
├── tests/
│   └── test_app.py
├── requirements.txt
└── .github/
    └── workflows/
        ├── ci.yml
        └── cd.yml
```
