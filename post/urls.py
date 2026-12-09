from django.urls import path
from .views import * 
urlpatterns = [
    path('post/add_post/',add_post,name="add_post"),
    path('post/see_post/',see_post,name="see_post"),
    path('post/update_post/<int:pk>',update_post,name="add_post"),
    path('post/delete_post/<int:pk>',delete_post,name="add_post"),
    path('post/see_o_post/',see_o_post,name="see_o_post"),
    path('post/update_o_post/',update_o_post,name="update_o_post"),
    path('post/delete_o_post/',delete_o_post,name="delete_o_post")
    
]
