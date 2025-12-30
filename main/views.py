from django.shortcuts import render
from rest_framework import viewsets
from django.contrib.auth import get_user_model
from .models import Article, Comment
from .serializers import UserSerializer, ArticleSerializer, CommentSerializer

User = get_user_model()

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class ArticleViewSet(viewsets.ModelViewSet):
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
