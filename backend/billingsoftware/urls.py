"""
URL configuration for billingsoftware project.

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
from django.urls import path, include, re_path
from rest_framework import routers
from django.conf import settings
from django.views.static import serve


from user.views import user_view, ReactAppView


router = routers.DefaultRouter()


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('djoser.urls')),
    path('api/auth/', include('djoser.urls.authtoken')),
    path('api/auth/', include('djoser.urls.jwt')),
    path('api/user/', user_view.as_view()),
    
    # Serve React static assets
    re_path(r'^assets/(?P<path>.*)$', serve, {'document_root': settings.STATICFILES_DIRS[0]}),
    # Serve static files from root of dist folder (images, svg, etc.)
    re_path(r'^(?P<path>.*\.(svg|png|jpg|jpeg|gif|ico|webp))$', serve, {'document_root': settings.FRONTEND_DIR}),
    
    # React app - must be last to catch all other routes
    path('', ReactAppView.as_view(), name='react_app'),
]
