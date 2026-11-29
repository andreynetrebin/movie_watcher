import json
import logging

from django.conf import settings
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from .handlers import handle_message_new

logger = logging.getLogger(__name__)


@csrf_exempt
@require_POST
def vk_callback(request):
    """Receive and acknowledge VK Community Callback API events."""
    if not getattr(settings, 'VK_ENABLED', False):
        return JsonResponse({'error': 'VK integration is disabled'}, status=503)

    group_id = getattr(settings, 'VK_GROUP_ID', 0)
    confirmation_token = getattr(settings, 'VK_CONFIRMATION_TOKEN', '')
    secret_key = getattr(settings, 'VK_SECRET_KEY', '')

    if not group_id or not confirmation_token:
        logger.error('VK Callback API is not configured: group ID or confirmation token is missing')
        return JsonResponse({'error': 'VK Callback API is not configured'}, status=503)

    try:
        payload = json.loads(request.body.decode('utf-8'))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    if not isinstance(payload, dict):
        return JsonResponse({'error': 'Invalid payload'}, status=400)

    if payload.get('group_id') != group_id:
        logger.warning('VK Callback API event rejected: unexpected group_id=%s', payload.get('group_id'))
        return JsonResponse({'error': 'Unexpected group'}, status=403)

    if secret_key and payload.get('secret') != secret_key:
        logger.warning('VK Callback API event rejected: invalid secret')
        return JsonResponse({'error': 'Invalid secret'}, status=403)

    event_type = payload.get('type')

    if event_type == 'confirmation':
        return HttpResponse(confirmation_token, content_type='text/plain; charset=utf-8')

    try:
        if event_type == 'message_new':
            handle_message_new(payload)
        else:
            logger.debug('VK Callback API event acknowledged: type=%s', event_type)
    except Exception:
        logger.exception('Error processing VK Callback API event: type=%s', event_type)
        return JsonResponse({'error': 'Event processing failed'}, status=500)

    return HttpResponse('ok', content_type='text/plain; charset=utf-8')
