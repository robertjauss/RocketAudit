from django.conf import settings
from rocketchat_API.rocketchat import RocketChat

rocket = RocketChat(
    user_id=settings.ROCKET_CHAT_USER_ID,
    auth_token=settings.ROCKET_CHAT_AUTH_TOKEN,
    server_url=settings.ROCKET_CHAT_ROOT_URL,
)