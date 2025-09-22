from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi
from rest_framework.views import APIView
from .models import Recipe
import os
from django.core.paginator import Paginator
class RecipeViewSet(APIView): 
    def get(self, request):
        try:
            # Lấy các tham số từ query string
            page = self.request.GET.get('page')
            limit = self.request.GET.get('limit')
            order_by = self.request.GET.get('order_by') or 'created_at'
            order = self.request.GET.get('order') or 'desc'
            
            filter = { 'is_trash': False }
            # Sắp xếp thứ tự
            if order == 'desc':
                order_prefix = '-'
            else:
                order_prefix = ''

            # Lấy danh sách các tỉnh đã sắp xếp
            recipes = Recipe.objects.filter(**filter).order_by(f'{order_prefix}{order_by}')
            
            # Phân trang nếu có page và limit
            if page and limit:
                try:
                    page = int(page)
                    limit = int(limit)
                    paginator = Paginator(recipes, limit)  # Phân trang với số bản ghi mỗi trang = limit
                    recipes_page = paginator.page(page)  # Lấy dữ liệu cho trang hiện tại
                except Exception as e:
                    return Response({
                        'success': False,
                        'message': f'Lỗi phân trang: {str(e)}'
                    }, status=status.HTTP_400_BAD_REQUEST)

                recipes_list = [
                    {
                        'id': item.id,
                        'name': item.name,
                        'slug': item.slug,
                        'name_non': item.name_non,
                        'content': item.content,
                        'created_at': item.created_at,
                        'updated_at': item.updated_at,
                        'is_trash': item.is_trash,
                    }
                    for item in recipes_page
                ]
                
                # Trả về dữ liệu phân trang
                return Response({
                    'success': True,
                    'data': recipes_list,
                    'paginator': {
                        'current_page': page,
                        'total_pages': paginator.num_pages,
                        'total': paginator.count,
                    }
                }, status=status.HTTP_200_OK)
            
            # Nếu không có page và limit, trả về toàn bộ danh sách
            else:
                recipes_list = [
                    {
                        'id': item.id,
                        'name': item.name,
                        'slug': item.slug,
                        'name_non': item.name_non,
                        'content': item.content,
                        'created_at': item.created_at,
                        'updated_at': item.updated_at,
                        'is_trash': item.is_trash,
                    }
                    for item in recipes
                ]
                return Response({
                    'success': True,
                    'data': recipes_list
                }, status=status.HTTP_200_OK)
        
        except Exception as e:
            return Response({
                'success': False,
                'message': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)