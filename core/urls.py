from django.urls import path
from . import views

urlpatterns = [
    path('robots.txt', views.robots, name='robots'),
    path('llms.txt', views.llms, name='llms'),
    path('', views.index, name='index'),
]
