from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .serializer import *
from .models import *
from .permissions import *



@api_view(['GET'])
@login_required
def post_show_api_vievs(request):
    post = Post.objects.filter(user = request.user)
    solarazier = Post_serializer(post, many=True)
    return Response(solarazier.data)








@api_view(['POST'])
@login_required
@custom_staff_required
def post_create_api_vievs(request):
    title = request.data.get('title')

    if not title:
        return Response({"message":'Отправте таск пожалуйста'})

    post = Post.objects.create(title = title, user = request.user)
    
    return Response({'message':'Таск создан', "post_id":post.id})






@api_view(['PUT'])
@login_required
def post_update_api_vievs(request, pk):
    
    post = Post.objects.filter(id = pk).first()

    if not post:
        return Response({"message":'етого поста нету'})

    title = request.data.get('title')

    if not title:
        return Response({"message":'Отправте title пожалуйста'})

    post.title = title
    post.save()
    
    return Response({'message':'Таск обновлен'})





@api_view(['DELETE'])
@login_required
def post_delete_api_vievs(request, pk):
    post = Post.objects.filter(id = pk).first()

    if not post:
        return Response({"message":'етого поста нету'})
    post.delete()
    
    return Response({'message':'Таск удален'})











@api_view(['POST'])
def post_create_with_serializer(request):

    serializer = Post_serializer(data = request.data)

    if serializer.is_valid():
        serializer.save(user=request.user)
        return Response({'message':'Пост успешно создан', 'post' : serializer.data})
    return Response(serializer.errors)







@api_view(['POST'])
@custom_login_requered
def post_update_with_serializer(request, pk):

    post = Post.objects.filter(id = pk).first()

    serializer = Post_serializer(post, data = request.data)

    if serializer.is_valid():
        serializer.save(user=request.user)
        return Response({'message':'Пост успешно обновлен', 'post' : serializer.data})
    return Response(serializer.errors)





@api_view(['POST'])
@custom_permission_requered(['complate_task'])
def post_complate_api_vievs(request, pk):
    post = Post.objects.filter(id = pk).first()

    if not post:
        return Response({"Такого поста нету"})
    
    post.status = True

    post.save()

    return Response({"Статус усспешно обновлен тепер он True 😎"})






@api_view(["GET", "POST"])
@has_permission_or_readonly(["add_post"])
def get_or_create(request):
    if request.method == "POST":
        title = request.data.get("title")

        Post.objects.create(
            title=title
        )

        return Response({"message": "Пост успешно создан"})

    posts = Post.objects.filter()
    
    serializer = Post_serializer(posts, many=True)
    return Response(serializer.data)



