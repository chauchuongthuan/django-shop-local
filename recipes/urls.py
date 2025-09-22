from django.urls import path
from .api import RecipeViewSet

urlpatterns = [
    path('', RecipeViewSet.as_view(), name='api_recipe_list'),
]

