from django.core.paginator import Paginator
from django.http.response import HttpResponse
from django.views import generic
from itertools import repeat

from .utils import rocket


class HomeView(generic.TemplateView):
    template_name = "pages/home.html"


class DmTableView(generic.TemplateView):
    template_name = "htmx/dm_table.html"


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        offset = (int(self.request.GET.get("page", 1)) - 1) * 10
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

        r = rocket.im_messages_others(
            room_id=chat_id,
            count=count,
            offset=offset,
        )
        r = r.json()
        if r["messages"]:
            print(r["messages"][0])
        context["participants"] = set()
        for message in r["messages"]:
            message["id"] = message["_id"]
            message["u"]["id"] = message["u"]["_id"]
            if (hidden := message.get("_hidden")) is not None:
                message["hidden"] = hidden
            context["participants"].add(message["u"]["username"])
        context["messages"] = r["messages"]
        context["next_offset"] = offset + count
        context["chat_id"] = chat_id
        context["participants"] = list(context["participants"])
        context["new_messages"] = len(r["messages"]) > 0
        return context


def delete_message_view(request):
    room_id = request.GET.get("room_id")
    msg_id = request.GET.get("msg_id")
    r = rocket.chat_delete(room_id=room_id, msg_id=msg_id)
    if r.ok:
        return HttpResponse("")
    return HttpResponse("", status=r.status_code)


def deactivate_user(request):
    user_id = request.GET.get("user_id")
    r = rocket.users_set_active_status(user_id=user_id, active_status=False)
    if r.ok:
        return HttpResponse("")
    return HttpResponse("", status=r.status_code)
