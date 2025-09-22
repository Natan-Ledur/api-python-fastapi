import os
from pathlib import Path

# Garantir que os testes usem o banco de testes
os.environ.setdefault("DATABASE_URL", "sqlite:///./test.db")

# Limpa o banco de testes no início da suite
_db = Path("./test.db")
if _db.exists():
    try:
        _db.unlink()
    except Exception:
        pass
