from django.conf import settings

def global_context(request):
    context = {
        "rocket_chat_root_url": settings.ROCKET_CHAT_ROOT_URL,
    }
    return context