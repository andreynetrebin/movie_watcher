import logging

logger = logging.getLogger(__name__)


def handle_message_new(event):
    """Handle an incoming VK message event.

    This first integration step deliberately records only routing metadata.
    Account linking, commands and film import will be added in later stages.
    """
    message = event.get('object', {}).get('message', {})
    if not message:
        # Older Callback API payloads may place the message directly in object.
        message = event.get('object', {})

    logger.info(
        'VK message_new received: peer_id=%s, from_id=%s, message_id=%s',
        message.get('peer_id'),
        message.get('from_id'),
        message.get('id'),
    )
