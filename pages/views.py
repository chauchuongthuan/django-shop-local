from django.http import JsonResponse
from django.shortcuts import render
from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db.models import Q
from django.contrib import messages
from django.urls import reverse
from django.utils.text import slugify

from coffee.upload import pathByDate, uploadFile, upload_editor_image
from .models import Page
from django.utils import timezone
import os
import urllib.parse
from bs4 import BeautifulSoup
from django.core.files.storage import default_storage
from django.contrib.auth.decorators import login_required

# Page Views
class PageListView:
    @login_required(login_url="login_cms")
    def list_pages(request):
        per_page_options = [10, 25, 50, 100]

        per_page = request.GET.get('per_page', 10)

        query_name_search = request.GET.get('name_search')
        pages = Page.objects.all()
        
        if query_name_search:
            pages = pages.filter(
                Q(name__icontains=query_name_search) |
                Q(content__icontains=query_name_search)
            )
            
        paginator = Paginator(pages, per_page)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        return render(request, 'pages/list.html', {'pages': page_obj, 'per_page_options': per_page_options, 'per_page': int(per_page),})
    
    @login_required(login_url="login_cms")
    def page_detail(request, code):
        page = get_object_or_404(Page, code=code)
        return render(request, 'pages/page_detail.html', {'page': page})
    
    @login_required(login_url="login_cms")
    def create_page(request):
        if request.method == 'POST':
            try:
                # Lấy dữ liệu từ request.POST
                name = request.POST.get('name')
                code = request.POST.get('code')

                exist_code = Page.objects.filter(code=code)
                if exist_code:
                    return JsonResponse({
                        'status': 'error',
                        'message': 'Code đã tồn tại'
                    }, status=400)
                
                
                page = Page(
                    name=name,
                    code=code,
                    content={},
                    meta_title=request.POST.get('meta_title'),
                    meta_description=request.POST.get('meta_description'),
                )
                page.save()
                
                return JsonResponse({
                    'status': 'success',
                    'message': 'Thêm trang thành công!',
                    'redirect': reverse('page-list')
                })
            except Exception as e:
                print("Error:", str(e))  # Debug log
                return JsonResponse({
                    'status': 'error',
                    'message': f'Lỗi khi thêm trang: {str(e)}'
                }, status=400)
        
        return render(request, 'pages/create.html')
    
    @login_required(login_url="login_cms")
    def update_page(request, pk):
        page = get_object_or_404(Page, pk=pk)
        if request.method == 'POST':
            try:
                # name = request.POST.get('name')
                # page.name = name
                # code = request.POST.get('code')

                # exist_code = Page.objects.filter(code=code).exclude(id=page.id)
                # if exist_code:
                #     return JsonResponse({
                #         'status': 'error',
                #         'message': 'Code đã tồn tại'
                #     }, status=400)
                # page.code = code

                discount_percent = request.POST.get('discount_percent')
                discount_until = request.POST.get('discount_until')
                title_feature_first = request.POST.get('title_feature_first')
                description_feature_first = request.POST.get('description_feature_first')
                title_feature_second = request.POST.get('title_feature_second')
                description_feature_second = request.POST.get('description_feature_second')
                title_feature_third = request.POST.get('title_feature_third')
                description_feature_third = request.POST.get('description_feature_third')

                image_banner_left = page.content.get('image_banner_left', '')
                image_banner_right = page.content.get('image_banner_right', '')
                image_best_deal = page.content.get('image_best_deal', '')
                image_best_seller_first = page.content.get('image_best_seller_first', '')
                image_best_seller_second = page.content.get('image_best_seller_second', '')
                image_best_seller_third = page.content.get('image_best_seller_third', '')
                background_feature_first = page.content.get('background_feature_first', '')
                background_feature_second = page.content.get('background_feature_second', '')
                background_feature_third = page.content.get('background_feature_third', '')
                logo_feature_first = page.content.get('logo_feature_first', '')
                logo_feature_second = page.content.get('logo_feature_second', '')
                logo_feature_third = page.content.get('logo_feature_third', '')
                image_new_arrival_first = page.content.get('image_new_arrival_first', '')
                image_new_arrival_second = page.content.get('image_new_arrival_second', '')
                image_new_arrival_third = page.content.get('image_new_arrival_third', '')

                meta_title = request.POST.get('meta_title')
                meta_description = request.POST.get('meta_description')

                content = {
                    'discount_percent': discount_percent,
                    'discount_until': discount_until,
                    'title_feature_first': title_feature_first,
                    'description_feature_first': description_feature_first,
                    'title_feature_second': title_feature_second,
                    'description_feature_second': description_feature_second,
                    'title_feature_third': title_feature_third,
                    'description_feature_third': description_feature_third,
                    'image_banner_left': image_banner_left,
                    'image_banner_right': image_banner_right,
                    'image_best_deal': image_best_deal,
                    'image_best_seller_first': image_best_seller_first,
                    'image_best_seller_second': image_best_seller_second,
                    'image_best_seller_third': image_best_seller_third,
                    'background_feature_first': background_feature_first,
                    'background_feature_second': background_feature_second,
                    'background_feature_third': background_feature_third,
                    'logo_feature_first': logo_feature_first,
                    'logo_feature_second': logo_feature_second,
                    'logo_feature_third': logo_feature_third,
                    'image_new_arrival_first': image_new_arrival_first,
                    'image_new_arrival_second': image_new_arrival_second,
                    'image_new_arrival_third': image_new_arrival_third,
                }

                for image_field in ['image_banner_left', 'image_banner_right', 'image_best_deal', 
                    'image_best_seller_first', 'image_best_seller_second', 'image_best_seller_third', 
                    'background_feature_first', 'background_feature_second', 'background_feature_third', 
                    'logo_feature_first', 'logo_feature_second', 'logo_feature_third', 
                    'image_new_arrival_first', 'image_new_arrival_second', 'image_new_arrival_third']:
                    if image_field in request.FILES and request.FILES[image_field].name != '':
                        try: 
                            image = request.FILES[image_field]
                            image_url = uploadFile({'file': image}, f'/page/{pathByDate()}/')
                            content[image_field] = image_url
                            print(f"{image_field} đã upload: {image_url}")
                        except Exception as e:
                            print(f"Lỗi khi upload {image_field}: {str(e)}")
                            raise ValueError(f'Lỗi khi upload {image_field}.')
                
                page.content = content
                page.meta_title = meta_title
                page.meta_description = meta_description

                page.save()
                return JsonResponse({
                    'status': 'success',
                    'message': 'Cập nhật trang thành công!',
                    'redirect': reverse('page-list')
                })
            except Exception as e:
                return JsonResponse({
                    'status': 'error',
                    'message': f'Lỗi khi cập nhật trang: {str(e)}'
                }, status=400)
        
        base_image_url = 'https://cdn.gotest.app/'
        if page.code == 'HOME':
            for image_field in ['image_banner_left', 'image_banner_right', 'image_best_deal', 
                    'image_best_seller_first', 'image_best_seller_second', 'image_best_seller_third', 
                    'background_feature_first', 'background_feature_second', 'background_feature_third', 
                    'logo_feature_first', 'logo_feature_second', 'logo_feature_third', 
                    'image_new_arrival_first', 'image_new_arrival_second', 'image_new_arrival_third']:
                image_url = page.content.get(image_field) if isinstance(page.content, dict) else None
                setattr(page, f'{image_field}_url', f"{base_image_url}{image_url}" if image_url else None)
        
        return render(request, 'pages/update.html', {'page': page})

    @login_required(login_url="login_cms")
    def delete_page(request, pk):
        page = get_object_or_404(Page, pk=pk)
        if request.method == 'POST':
            try: 
                page.delete()
                return JsonResponse({
                    'status': 'success',
                    'message': 'Xóa trang thành công!',
                }, status=200)
            except Exception as e:
                return JsonResponse({
                    'status': 'error',
                    'message': f'Lỗi khi xóa trang: {str(e)}',
                }, status=400)