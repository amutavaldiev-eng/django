from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import *
from .serializer import PostSerializer
from django.contrib.auth.decorators import login_required


@api_view(['POST'])
@login_required
def add_post(request):
    serializer = PostSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET"])
@login_required
def see_post(request):
    posts = Post.objects.filter(user=request.user)
    serializer = PostSerializer(posts, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(["PUT","PATCH"])
@login_required
def update_post(request,pk):
    post = Post.objects.filter(id=pk,user=request.user).first()
    if not post:
        return Response({"error":"post not found"},status=status.HTTP_404_NOT_FOUND)
    serializer = PostSerializer(post,data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



@api_view(["DELETE"])
@login_required
def delete_post(request,pk):
    post = Post.objects.filter(id=pk,user=request.user).first()
    if not post:
        return Response({"error":"post not found"},status=status.HTTP_404_NOT_FOUND)
    post.delete()
    return Response({"message":"Post deleted succsec"},status=status.HTTP_200_OK)


@api_view(["POST"])
@login_required
def add_o_post(request):
    title = request.data.get("title")
    if not title:
        return Response({"error":"Enter post"},status=status.HTTP_400_BAD_REQUEST)
    Post.objects.create(user=request.user,title=title)
    return Response({'message':"create succses"},status=status.HTTP_201_CREATED)


@api_view(["GET"])
@login_required
def see_o_post(request):
    posts = Post.objects.filter(user=request.user)
    if not posts:
        return Response({'error':"post not found"},status=status.HTTP_404_NOT_FOUND)
    data = []
    for post in posts:
        data.append(
            {
                "id":post.id,
                "title":post.title,
            }
        )
    return Response(data, status=status.HTTP_200_OK)



@api_view(["PUT"])
@login_required
def update_o_post(request, pk):
    title = request.data.get("title")
    post = Post.objects.filter(id=pk, user=request.user).first()
    if not post:
        return Response({"error": "Post not found"},status=status.HTTP_404_NOT_FOUND)
    if not title:
        return Response({"error": "Enter post"},status=status.HTTP_400_BAD_REQUEST)
    post.title=title
    post.save()
    return Response({"message": "Update success"},status=status.HTTP_200_OK)


@api_view(["DELETE"])
@login_required
def delete_o_post(request,pk):
    post = Post.objects.filter(id=pk,user=request.user).first()
    if not post:
        return Response({"error":"post not found"},status=status.HTTP_404_NOT_FOUND)
    post.delete()
    return Response({"message":"Post deleted succsec"},status=status.HTTP_200_OK)