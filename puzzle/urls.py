"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('check/', views.check_password, name='check'),
    path('secret/', views.secret, name='secret'),

    path('nobody/', views.puzzle1, name='puzzle1'),
    path('sequence/<int:number>/', views.puzzle2, name='puzzle2'),
    path('void/', views.puzzle3, name='puzzle3'),
    path('cipher/', views.cipher_intro, name='cipher'),
    path('cipher/<slug:answer>/', views.puzzle4, name='puzzle4'),
    path('archive/<int:year>/<int:month>/', views.puzzle5, name='puzzle5'),

    path('admin/', views.trap, name='trap1'),
    path('answer/', views.trap, name='trap2'),
    path('password/', views.trap, name='trap3'),

    path('signal/', views.signal_intro, name='signal'),
    path('signal/<slug:code>/', views.puzzle6, name='puzzle6'),
]
