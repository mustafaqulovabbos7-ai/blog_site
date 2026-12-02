from django.urls import path
from . import views

app_name = 'blogapp'

urlpatterns = [
    # Maqolalar ro'yxati (Class-Based View)
    path('', views.PostListView.as_view(), name='post_list'),

    # Maqolaning batafsil sahifasi (get_absolute_url bilan bir xil tartibda)
    path('<int:year>/<int:month>/<int:day>/<slug:slug>/', views.post_detail, name='post_detail'),

    # Maqolani email orqali ulashish
    path('<int:post_id>/share/', views.post_share, name='post_share'),
]