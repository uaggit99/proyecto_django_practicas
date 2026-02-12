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
from Libreria.views import libros, enSistema, libros2, detallelibro

urlpatterns = [
    path('admin/', admin.site.urls),
    #path('saludar/', saludos)
    path('libros/', libros),
    #path('libros/<str:nombre>/<str:autor>/', libros),
    #path('libros/<str:nombre>/', libros),
    #path('libros/<str:autor>/', libros),
    path('libros/e_sistema', enSistema),
    path('libros2/', libros2, name='libros2'),
    path('libros2/detalle/', detallelibro, name='detallelibro'),
]
