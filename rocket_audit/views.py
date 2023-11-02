import json

from datetime import datetime
from django.http import JsonResponse, HttpResponseForbidden
from django.shortcuts import redirect
from django.views import generic
from rocketchat_API.rocketchat import RocketChat


class HomeView(generic.TemplateView):
    template_name = "pages/home.html"

    def dispatch(self, request, *args, **kwargs):
        if not request.COOKIES.keys() >= {"root_instance", "user_id", "auth_token"}:
            return redirect("settings")
        return super().dispatch(request, *args, **kwargs)


class SettingsView(generic.TemplateView):
    template_name = "pages/settings.html"


def get_im_list(request):
    cookies = request.COOKIES
    rocket = RocketChat(
        user_id=cookies.get("user_id"),
        auth_token=cookies.get("auth_token"),
        server_url=cookies.get("root_instance")
    )
    list_everyone = rocket.im_list_everyone()
    if not list_everyone.ok:
        if list_everyone.status_code == 403:
            return HttpResponseForbidden(
                "You are not authorized to use this. Please use an auth token from an admin account."
            )
    list_everyone = list_everyone.json()
    for entry in list_everyone["ims"]:
        entry["id"] = entry.pop("_id")
        entry["updatedAt"] = datetime.fromisoformat(entry.pop("_updatedAt"))
    return JsonResponse(list_everyone["ims"], safe=False)


def get_dm_view(request):
    cookies = request.COOKIES
    rocket = RocketChat(
        user_id=cookies.get("user_id"),
        auth_token=cookies.get("auth_token"),
        server_url=cookies.get("root_instance")
    )
    data = json.loads(request.body)
    room_id = data.get("room_id")
    messages = rocket.im_messages_others(room_id=room_id).json()

    return JsonResponse(messages, safe=False)
