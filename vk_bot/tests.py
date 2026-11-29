import json
from unittest.mock import patch

from django.test import TestCase, override_settings
from django.urls import reverse


@override_settings(
    VK_ENABLED=True,
    VK_GROUP_ID=243824332,
    VK_CONFIRMATION_TOKEN='test-confirmation-token',
    VK_SECRET_KEY='test-secret',
)
class VkCallbackTests(TestCase):
    url = reverse('vk_bot:callback')

    def post_event(self, event_type, **extra):
        payload = {
            'type': event_type,
            'group_id': 243824332,
            'secret': 'test-secret',
        }
        payload.update(extra)
        return self.client.post(
            self.url,
            data=json.dumps(payload),
            content_type='application/json',
        )

    def test_confirmation_returns_confirmation_token(self):
        response = self.post_event('confirmation')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), 'test-confirmation-token')

    @patch('vk_bot.views.handle_message_new')
    def test_message_new_is_dispatched_and_acknowledged(self, handler):
        event = {
            'type': 'message_new',
            'group_id': 243824332,
            'secret': 'test-secret',
            'object': {'message': {'peer_id': 3224704, 'from_id': 3224704, 'id': 2}},
        }
        response = self.client.post(
            self.url,
            data=json.dumps(event),
            content_type='application/json',
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.content.decode(), 'ok')
        handler.assert_called_once_with(event)

    def test_invalid_secret_is_rejected(self):
        response = self.post_event('message_new', secret='wrong-secret')
        self.assertEqual(response.status_code, 403)

    def test_unexpected_group_is_rejected(self):
        response = self.post_event('message_new', group_id=123)
        self.assertEqual(response.status_code, 403)

    def test_invalid_json_is_rejected(self):
        response = self.client.post(self.url, data='{', content_type='application/json')
        self.assertEqual(response.status_code, 400)

    def test_get_is_not_allowed(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 405)


@override_settings(VK_ENABLED=False)
class VkCallbackDisabledTests(TestCase):
    def test_callback_is_disabled_by_default(self):
        response = self.client.post(
            reverse('vk_bot:callback'),
            data='{}',
            content_type='application/json',
        )
        self.assertEqual(response.status_code, 503)
