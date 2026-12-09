from django.shortcuts import render
from django.contrib.auth.models import User
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate,login,logout
# Create your views here. 


@api_view(["POST"])
def register(request):
    username = request.data.get("username")
    password = request.data.get("password")
    password2 = request.data.get("password2")
    if not username or not password or not password2:
        return Response({"error":"comlete all"},status=status.HTTP_400_BAD_REQUEST)
    if password2 != password:
        return Response({"error":"Both passwords not match"},status=status.HTTP_400_BAD_REQUEST)
    user =  User.objects.filter(username=username).exists()
    if user:
        return Response({"error":"This username token"},status=status.HTTP_400_BAD_REQUEST)
    user = User.objects.create_user(username=username,password=password)
    return Response({"message":"Account created"},status=status.HTTP_201_CREATED)


@api_view(["POST"])
def login_user(request):
    username = request.data.get("username")
    password = request.data.get("password")
    if not username or not password:
        return Response({"error":"comlete all"},status=status.HTTP_400_BAD_REQUEST)
    user = authenticate(request,username=username, password=password)
    if not user:
        return Response({"error":"This username or password invalid"},status=status.HTTP_404_NOT_FOUND)
    login(request, user)
    return Response({"message":"login succses"},status=status.HTTP_200_OK)



@api_view(["GET"])
@login_required
def logout_user(request):
    logout(request)
    return Response({"message":"Logout sucsses"},status=status.HTTP_200_OK)