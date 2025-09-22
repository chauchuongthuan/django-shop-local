"""
URL configuration for coffee project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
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
from django.urls import path,include,re_path
from django.conf import settings
from django.conf.urls.static import static
from coffee.views import HomeView
from django.views.static import serve
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework import permissions
import os
schema_view = get_schema_view(
    openapi.Info(
        title="Blog API",
        default_version='v1',
        description="A sample API for learning DRF",
        terms_of_service="https://www.google.com/policies/terms/",
        contact=openapi.Contact(email="riajulkashem@gmail.com"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
    url=os.getenv("SELF_URL"),
)

from cms import views as cms_views
from django_ckeditor_5 import views as ckeditor_views
from django.views.decorators.csrf import csrf_exempt
from django.views.static import serve
from recipes.views import RecipeListView, RecipeCreateView, RecipeEditView, RecipeDeleteView
urlpatterns = [
    path('admin/', admin.site.urls),
    
    path('ckeditor5/', include('django_ckeditor_5.urls')),
    path('ckeditor5/image_upload/', csrf_exempt(ckeditor_views.upload_file), name='ckeditor_image_upload'),
    
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('api/v1/recipes/', include('recipes.urls')),

    # CMS
    path('cms/', cms_views.index, name='index'),
    
    #  Recipes
    path('cms/recipes', RecipeListView.as_view(), name='recipe_list'),
    path('cms/recipes/add/', RecipeCreateView.as_view(), name='recipe_create'),
    path('cms/recipes/edit/<uuid:pk>', RecipeEditView.as_view(), name='recipe_edit'),
    path('cms/recipes/delete/<uuid:pk>', RecipeDeleteView.as_view(), name='recipe_delete'),
    
    path('', HomeView.as_view(), name='home_page'),

]
# if settings.DEBUG:
#     urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
if settings.DEBUG:
    urlpatterns += [
        re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
    ]
