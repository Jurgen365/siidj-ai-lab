# siidj-ai-lab

Utilidad mínima para **cargar código SIID válido generado por IA**.

## Uso

```python
from siid_loader import load_valid_siid_code

ai_output = """\n```siid
SIID_CREATE USER_123
SIID_ASSIGN ROLE_ADMIN
```\n"""

code = load_valid_siid_code(ai_output)
print(code)
```

## Regla de validación

- Se extrae el primer bloque de código (` ```siid ` o cualquier bloque fenced como fallback).
- Cada línea no vacía debe iniciar con `SIID`.
- Si no hay código SIID válido, se lanza `ValueError`.
