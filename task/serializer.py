from rest_framework.serializers import ModelSerializer
from .models import *




class Post_serializer(ModelSerializer):
    class Meta:
        model = Post
        fields = ['id', 'title']




