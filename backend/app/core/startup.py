import logging

from backend.app.config import Settings

logger = logging.getLogger("sidewatch")
MIN_KEY_LENGTH = 32


def find_problems(s: Settings) -> list[str]:
    key = s.secret_key.strip()
    if len(key) < MIN_KEY_LENGTH or key.lower().startswith(("change-me", "replace-with")):
        return [f"SECRET_KEY is a placeholder or shorter than {MIN_KEY_LENGTH} characters."]
    return []


def enforce_secure_settings(s: Settings) -> list[str]:
    """Production refuses to start with an insecure config; development only warns."""
    problems = find_problems(s)
    if problems and s.app_env == "production":
        raise RuntimeError("Refusing to start in production: " + " ".join(problems))
    for p in problems:
        logger.warning("Insecure setting: %s", p)
    return problems
