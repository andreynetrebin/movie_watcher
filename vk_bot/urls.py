from django.urls import path

from . import views

app_name = 'vk_bot'

urlpatterns = [
    path('callback/', views.vk_callback, name='callback'),
]
