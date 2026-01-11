from typing import Optional

from fastapi import Depends
from loguru import logger
from redis import Redis

from core.settings import Settings, get_settings


def get_redis_client(settings: Settings = Depends(get_settings)) -> Optional[Redis]:
    try:
        return Redis.from_url(settings.redis_dsn, decode_responses=True)
    except Exception as exc:  # pragma: no cover - defensive
        logger.warning('Failed to init redis client: {}', exc)
        return None
