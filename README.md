# Contoso Risk Engine

PSM demonstration code. Contoso is fictitious; this repository exists so Product Security Manager (PSM) can read its tags, lock file, security folder, and alerts in a demo. It holds no secrets and is not used in production.

A FastAPI service that scores payment instructions for fraud risk with rules from a YAML file.

```
poetry install
poetry run uvicorn risk_engine.app:app
```

Dependencies are pinned in `poetry.lock`.

## Security

See [SECURITY.md](SECURITY.md) and the [security folder](security/README.md).
