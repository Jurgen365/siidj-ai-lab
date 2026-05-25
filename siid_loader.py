import re

_SIID_FENCED_BLOCK = re.compile(r"```\s*siid\s*\n(?P<code>[\s\S]*?)```", re.IGNORECASE)
_ANY_FENCED_BLOCK = re.compile(r"```\s*[a-zA-Z0-9_-]*\s*\n(?P<code>[\s\S]*?)```")


def _extract_candidate_code(ai_output: str) -> str:
    if not ai_output or not ai_output.strip():
        return ""

    siid_match = _SIID_FENCED_BLOCK.search(ai_output)
    if siid_match:
        return siid_match.group("code").strip()

    generic_match = _ANY_FENCED_BLOCK.search(ai_output)
    if generic_match:
        return generic_match.group("code").strip()

    return ai_output.strip()


def is_valid_siid_code(code: str) -> bool:
    if not code or not code.strip():
        return False

    if "```" in code:
        return False

    for line in code.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if not stripped.upper().startswith("SIID"):
            return False

    return True


def load_valid_siid_code(ai_output: str) -> str:
    """Extracts SIID code from AI output and validates it before returning."""
    code = _extract_candidate_code(ai_output)
    if not is_valid_siid_code(code):
        raise ValueError("No se encontró código SIID válido en la salida de la IA.")

    return code
