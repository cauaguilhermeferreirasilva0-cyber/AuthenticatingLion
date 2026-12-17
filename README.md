# Authenticating Lion

Plataforma de autenticação, gestão de projetos e distribuição de atualizações assinadas.

## Estado da entrega

Esta versão implementa o núcleo de updates: geração de identificadores, formato principal `.upd` (com compatibilidade `.update`), formato complementar `.upd-add`, SHA-256, suporte a assinaturas Ed25519, verificação contra path traversal, cliente Python, API FastAPI e interface desktop PySide6 opcional. O cadastro completo, e-mail, Argon2id e JWT ficam na próxima etapa do servidor.

O banco padrão local usa SQLite para facilitar desenvolvimento. O `docker-compose.yml` fornece PostgreSQL para implantação.

## Executar

```bash
python -m venv .venv
.venv/bin/pip install -e '.[test,desktop]'
.venv/bin/uvicorn server.main:app --reload
.venv/bin/pytest
```

A API fica em `http://127.0.0.1:8000/docs`. Para abrir o desktop: `python desktop/main.py`.

## Empacotamento

Windows: `pyinstaller --noconfirm --onefile --windowed desktop/main.py`.

APK: a camada `client/authenticating_lion` não depende de PySide6 e pode ser reutilizada em uma UI Android, por exemplo com Kivy ou BeeWare. A geração do APK exige Android SDK/NDK e será feita na etapa mobile, sem colocar segredos de assinatura no aplicativo.

## Segurança

A chave privada de assinatura deve existir apenas no servidor de publicação. Clientes recebem somente a chave pública. Pacotes são imutáveis após publicação. Scripts são bloqueados por padrão no instalador e exigem uma política explícita.
