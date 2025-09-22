from django.views.generic import ListView, DetailView
from django.views import View
from django.core.paginator import Paginator
from django.db.models import Q
import os
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.contrib import messages
from .models import Recipe, recipe_collection
from django.http import JsonResponse
from coffee.helpers import non_accent_vietnamese
from coffee.upload import pathByDate, uploadFile
from cms.middlewares import PermissionRequired
from django.utils import timezone
from django.utils.text import slugify
class RecipeListView(PermissionRequired, ListView):
    model = Recipe
    context_object_name = 'recipes'
    template_name = 'components/cms/recipe/list.html'
    paginate_by = 10
    base_url = os.getenv('R2_URL')

    def get_queryset(self):
        queryset = Recipe.objects.filter(is_trash=False).order_by('-created_at')
        search_query = self.request.GET.get('search')
        if search_query:
            search_query = non_accent_vietnamese(search_query)
            queryset = queryset.filter(Q(name_non__icontains=search_query))
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        search_query = self.request.GET.get('search', '')
        context['search_query'] = search_query
        per_page = self.request.GET.get('per_page', self.paginate_by)
        try:
            per_page = int(per_page)
            self.paginate_by = per_page
        except ValueError:
            per_page = self.paginate_by
        
        context['per_page'] = per_page
        context['per_page_options'] = [10, 25, 50, 100]

        recipes = self.get_queryset()
        paginator = Paginator(recipes, self.paginate_by)
        page = self.request.GET.get('page')
        context['recipes'] = paginator.get_page(page)
        context['base_url']=self.base_url
        return context

class RecipeCreateView(PermissionRequired, View):
    permission_required = 'recipes.add_recipe'
    def get(self, request):
        return render(request, 'components/cms/recipe/add.html')

    def post(self, request):
        try: 
            print(request.FILES)
            
            name = request.POST.get('name')
            content = request.POST.get('content')
            name_non = non_accent_vietnamese(name)
            slug = slugify(name_non)
            exist_slug = Recipe.objects.filter(slug=slug).exists()
            if exist_slug:
                messages.error(request, 'Slug đã tồn tại')
                return self.get(request)
            recipe = Recipe(
                name=name,
                name_non=name_non,
                slug=slug,
                content=content
            )
            # recipe_collection.insert_one({
            #     'name': name,
            #     'name_non': name_non,
            #     'slug': slug,
            #     'content': content
            # })
            recipe.save()

        except Exception as e:
            print(f"Lỗi không mong đợi xảy ra: {str(e)}")
            messages.error(request, f'Đã xảy ra lỗi khi tạo khu vực: {str(e)}')
            return self.get(request)
         
        return redirect('recipe_list')

class RecipeEditView(PermissionRequired, View):
    def get(self, request, pk):
        recipe = get_object_or_404(Recipe, pk=pk)
        context = {
            'recipe': recipe
        }
        return render(request, 'components/cms/recipe/edit.html', context)

    def post(self, request, pk):
        try:
            recipe = get_object_or_404(Recipe, pk=pk)

            name = request.POST.get('name')
            content = request.POST.get('content')
            name_non = non_accent_vietnamese(name)
            slug = slugify(name_non)
            exist_slug = Recipe.objects.filter(slug=slug).exclude(pk=recipe.pk).exists()
            if exist_slug:
                messages.error(request, 'Slug đã tồn tại')
                return self.get(request, pk)
            recipe.name = name
            recipe.name_non = name_non
            recipe.slug = slug
            recipe.content = content
            recipe.save()
            return redirect('recipe_list')
        except Exception as e:
            print(f"Lỗi không mong đợi xảy ra: {str(e)}")
            messages.error(request, f'Đã xảy ra lỗi khi sửa khu vực: {str(e)}')
            return self.get(request, pk)

class RecipeDeleteView(PermissionRequired, View):
    permission_required = 'recipes.delete_recipe'
    def get(self, request, pk):
        recipe = get_object_or_404(Recipe, pk=pk)
        return render(request, 'components/common/cms/confirm_modal.html', {'recipe': recipe})

    def post(self, request, pk):
        print("xoá")
        print(pk)
        recipe = get_object_or_404(Recipe, pk=pk)
        recipe.is_trash = True
        today = timezone.now()
        recipe.slug = f'{recipe.slug}-DELETED-{today}'
        recipe.save()
        messages.success(request, 'Xóa thành công!')
        return JsonResponse({'success': True, 'message': 'Xóa thành công.'}, status=200)
