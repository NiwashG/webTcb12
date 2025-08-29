
from django.contrib import admin
from django.urls import path,include
from .views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path("",home),
    path("index/",home),
    path("about/",about),
    path("services/",Serveices),
    path("emp/",include('emp.urls')),
    # path('', include('emp.urls')),
    
]
