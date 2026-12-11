from django.urls import path
from .views import *


urlpatterns = [
    path('', post_show_api_vievs, name='post_list_api_vievs'),
    path('create', post_create_api_vievs, name='post_create_api_vievs'),
    path('update/<int:pk>', post_update_api_vievs, name='post_update_api_vievs'),
    path('delete/<int:pk>', post_delete_api_vievs, name='post_delete_api_vievs'),
    path('create_with_serializer', post_create_with_serializer, name='post_create_with_serializer'),
    path('update_with_serializer/<int:pk>', post_update_with_serializer, name='post_update_with_serializer'),
    path('comlate/<int:pk>', post_complate_api_vievs, name='post_complate_api_vievs'),
    path('get_or_create', get_or_create, name='get_or_create')
]
