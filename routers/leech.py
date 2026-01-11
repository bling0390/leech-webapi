from typing import Optional

from fastapi import APIRouter, Depends, Request
from loguru import logger
from redis import Redis

from constants import HEADER_IDEMPOTENCY_KEY, HEADER_REQUEST_ID, ParseStatus
from core.security import api_key_auth
from core.settings import Settings, get_settings
from deps import get_redis_client
from schemas.base import ErrorResponse
from schemas.leech import LeechRequest, LeechResponseData, LeechSuccessResponse
from services.idem_service import IdempotencyService
from services.queue_service import QueueService

router = APIRouter(prefix='', tags=['leech'])


@router.post(
    '/leech',
    response_model=LeechSuccessResponse,
    responses={
        400: {'model': ErrorResponse},
        401: {'model': ErrorResponse},
        500: {'model': ErrorResponse},
        503: {'model': ErrorResponse},
    },
    dependencies=[Depends(api_key_auth)],
)
async def leech_endpoint(
    payload: LeechRequest,
    request: Request,
    settings: Settings = Depends(get_settings),
    redis_client: Optional[Redis] = Depends(get_redis_client),
):
    request_id = request.headers.get(HEADER_REQUEST_ID)
    idempotency_key = request.headers.get(HEADER_IDEMPOTENCY_KEY)
    idem_service = IdempotencyService(redis_client)

    # TODO remove
    if idempotency_key:
        cached = idem_service.get(idempotency_key)
        if cached and cached.get('task_id'):
            task_id = cached['task_id']
            files = cached.get('files', [])
            logger.bind(
                request_id=request_id,
                idempotency_key=idempotency_key,
                task_id=task_id,
                file_count=len(files) if isinstance(files, list) else 0,
            ).info('idempotency.hit')
            return LeechSuccessResponse(
                code=0,
                message='success',
                request_id=request_id,
                data=LeechResponseData(
                    task_id=task_id,
                    status=ParseStatus.QUEUED,
                    files=files if isinstance(files, list) else [],
                ),
            )

    task_id = QueueService(settings).enqueue({
        'link': payload.link,
        'request_id': request_id,
        'sync_path': payload.path,
        'sync_tool': payload.tool
    })

    if idempotency_key:
        idem_service.set(
            idempotency_key,
            {
                'task_id': task_id,
                'link': payload.link,
            },
        )

    logger.bind(
        request_id=request_id,
        link=payload.link,
        task_id=task_id
    ).info('leech.enqueued')

    return LeechSuccessResponse(
        code=0,
        message='success',
        request_id=request_id,
        data=LeechResponseData(
            task_id=task_id,
            status=ParseStatus.QUEUED
        ),
    )
