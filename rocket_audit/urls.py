"""rocket_audit URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path
from rocket_audit import views

urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
    path("dm_table/", views.DmTableView.as_view(), name="dm-table"),
    path("messages/", views.MessagesView.as_view(), name="messages"),
    path("messages/delete/", views.delete_message_view, name="delete_message"),
    path("users/deactivate/", views.deactivate_user, name="deactivate_user"),
]
