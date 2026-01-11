from typing import Any

from celery import Celery
from loguru import logger

from config.config import CELERY_PARSE_TASK_FUNCTION_NAME, CELERY_PARSE_QUEUE_NAME
from core.errors import QueueUnavailable
from core.settings import Settings


class QueueService:
    def __init__(self, settings: Settings):
        self.settings = settings
        self._celery: Celery | None = None

    def _get_celery(self) -> Celery:
        if self._celery:
            return self._celery

        try:
            from tool.celery_client import celery_client

            self._celery = celery_client
            return self._celery
        except Exception as exc:  # pragma: no cover - fallback path
            logger.warning('Falling back to standalone Celery app: {}', exc)

    def enqueue(self, payload: dict[str, Any]) -> str:
        try:
            task = self._get_celery().send_task(
                CELERY_PARSE_TASK_FUNCTION_NAME,
                kwargs=payload,
                queue=CELERY_PARSE_QUEUE_NAME,
            )
            logger.bind(
                request_id=payload.get('request_id'),
                task_id=task.id,
                queue=CELERY_PARSE_QUEUE_NAME,
            ).success('queue.enqueued')
            return task.id
        except Exception as exc:
            logger.bind(
                request_id=payload.get('request_id'),
                queue=CELERY_PARSE_QUEUE_NAME,
            ).opt(exception=exc).error('Failed to enqueue task')
            raise QueueUnavailable('Failed to enqueue task')
