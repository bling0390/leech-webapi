from loguru import logger
from functools import lru_cache
from typing import Optional

from pydantic import Field
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    api_key: Optional[str] = Field(default=None, alias='API_KEY')  # TODO remove

    @property
    def redis_dsn(self) -> str:
        try:
            from config.config import REDIS_HOST, REDIS_PORT, REDIS_PASSWORD

            if REDIS_HOST:
                password = f':{REDIS_PASSWORD}@' if REDIS_PASSWORD else ''
                return f'redis://{password}{REDIS_HOST}:{REDIS_PORT}/0'
        except Exception as exc:  # pragma: no cover - defensive
            logger.error('Failed to load redis config from config.config: %s', exc)


@lru_cache
def get_settings() -> Settings:
    return Settings()

