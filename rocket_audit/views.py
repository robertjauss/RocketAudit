from django.conf import settings
from django.core.paginator import Paginator
from django.views import generic
from itertools import repeat
from rocketchat_API.rocketchat import RocketChat


class HomeView(generic.TemplateView):
    template_name = "pages/home.html"


class SettingsView(generic.TemplateView):
    template_name = "pages/settings.html"


class DmTableView(generic.TemplateView):
    template_name = "htmx/dm_table.html"


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        offset = (int(self.request.GET.get("page", 1)) - 1) * 10
        rocket = RocketChat(
            user_id=settings.ROCKET_CHAT_USER_ID,
            auth_token=settings.ROCKET_CHAT_AUTH_TOKEN,
            server_url=settings.ROCKET_CHAT_ROOT_URL,
        )
        r = rocket.im_list_everyone(
            count=self.request.GET.get("count", 10),
            offset=offset,
            sort='{"_updatedAt": -1}',
        )
        r = r.json()
        for item in r["ims"]:
            item["updatedAt"] = item["_updatedAt"]
            item["id"] = item["_id"]
        context["response"] = r
        paginator = Paginator(list(repeat("i", r["total"])), 10)
        context["page_obj"] = paginator.get_page(self.request.GET.get("page", 1))
        return context


class MessagesView(generic.TemplateView):
    template_name = "htmx/messages.html"


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        chat_id = self.request.GET.get("id")
        count = int(self.request.GET.get("count", 20))
        offset = int(self.request.GET.get("offset", 0))

        rocket = RocketChat(
            user_id=settings.ROCKET_CHAT_USER_ID,
            auth_token=settings.ROCKET_CHAT_AUTH_TOKEN,
            server_url=settings.ROCKET_CHAT_ROOT_URL,
        )

        r = rocket.im_messages_others(
            room_id=chat_id,
            count=count,
            offset=offset,
        )
        r = r.json()
        context["participants"] = set()
        for message in r["messages"]:
            message["id"] = message["_id"]
            context["participants"].add(message["u"]["username"])
        context["messages"] = r["messages"]
        context["next_offset"] = offset + count
        context["chat_id"] = chat_id
        context["participants"] = list(context["participants"])
        context["new_messages"] = len(r["messages"]) > 0
        return context
