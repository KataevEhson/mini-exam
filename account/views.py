from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, logout, login





@api_view(['POST'])
def user_create_api_vievs(request):
    username = request.data.get('username')
    password = request.data.get('password')
    password2 = request.data.get('password2')

    user = User.objects.filter(username = username).first()

    if user:
        return Response({'message':'Сори но такой ник уде занят'})

    if not username or not password:
        return Response({'message':'Все поля обезателные'})

    if password != password2:
        return Response({'message':'Пароли не совподают!!'})


    user = User.objects.create_user(username = username, password = password2)
    return Response({'message':'Акаунт создан!!'})




@api_view(['POST'])
def user_login_api_vievs(request):
    username = request.data.get('username')
    password = request.data.get('password')

    if username and password:
        user = authenticate(request, username = username, password = password)

    if user is not None:
        login(request, user)
        return Response({'message':'Успешно'})

    return Response({'meeesage':'Вы успешно залогинелис '})






@api_view(['POST'])
def user_logout_api_vievs(request):
    logout(request)
    return Response({'message':'Вы успешно вышли'})