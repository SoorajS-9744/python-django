from django.urls import path
from . import views

urlpatterns = [

    path('',views.hom,name='hom'),
    path('reg/',views.register,name='register'),
    path('logout/',views.log_out,name='logout'),       
]