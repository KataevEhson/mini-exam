from django.urls import path
from .views import *


urlpatterns = [
    path('create_user', user_create_api_vievs, name='user_create_api_vievs'),
    path('login', user_login_api_vievs, name='user_create_api_vievs'),
    path('logout', user_logout_api_vievs, name='user_logout_api_vievs')

]
