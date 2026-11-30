from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT = Path(__file__).resolve().parent.parent

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=str(ROOT / '.env'), extra='ignore')
    openai_api_key: str = ''
    openai_base_url: str = 'https://api.openai.com/v1'
    llm_model: str = 'gpt-4o-mini'
    embedding_model: str = 'text-embedding-3-small'
    max_upload_bytes: int = 10 * 1024 * 1024
    chunk_size: int = 800
    chunk_overlap: int = 120
    top_k: int = 4
    max_iterations: int = 6
    api_timeout: float = 30
    task_timeout: float = 180
    data_dir: Path = ROOT / 'data'

settings = Settings()
settings.data_dir.mkdir(parents=True, exist_ok=True)
