from django.urls import path
from .views import PageListView

urlpatterns = [
    # Page URLs
    path('', PageListView.list_pages, name='page-list'),
    path('create/', PageListView.create_page, name='page-create'),
    path('<int:pk>/', PageListView.page_detail, name='page-detail'),
    path('<int:pk>/update/', PageListView.update_page, name='page-update'),
    path('<int:pk>/delete/', PageListView.delete_page, name='page-delete'),
]
