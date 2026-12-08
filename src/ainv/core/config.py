from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


def _get_project_root() -> Path:
    current = Path(__file__).parent
    while not (current / "uv.lock").exists() and not (current / "pyproject.toml").exists():
        if current.parent == current:
            return Path.cwd()
        current = current.parent
    return current


class Config(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_ignore_empty=True,
        extra="ignore",
    )

    # ==========================================
    # OPENROUTER
    # ==========================================
    OPENROUTER_API_KEY: str = ""
    OPENROUTER_MODEL: str = ""

    # ==========================================
    # OLLAMA
    # ==========================================
    OLLAMA_BASE_URL: str = ""
    OLLAMA_API_KEY: str = ""
    OLLAMA_MODEL: str = ""

    # ==========================================
    # File Paths
    # ==========================================
    PROJECT_ROOT: Path = _get_project_root()
    PROMPTS_DIR: str = "prompts"
    DATA_DIR: str = "data"

    @property
    def prompts_path(self) -> Path:
        """Get absolute path to prompts directory."""
        path = Path(self.PROMPTS_DIR)
        return path if path.is_absolute() else self.PROJECT_ROOT / path

    @property
    def data_path(self) -> Path:
        """Get absolute path to data directory."""
        path = Path(self.DATA_DIR)
        return path if path.is_absolute() else self.PROJECT_ROOT / path


config = Config()
