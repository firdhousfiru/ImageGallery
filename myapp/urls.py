from django.urls import path
from . import views

urlpatterns=[
    
    path('',views.upload,name='upload'),
    path('gallery/',views.gallery,name='gallery'),
    path('delete/<int:id>/', views.delete_image, name='delete_image'),
]