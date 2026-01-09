from django.urls import path
from . import views

urlpatterns = [
    path('', views.list_siswa, name='list_siswa'),
    path('add/', views.add_siswa, name='add_siswa'),
    path('edit/<int:id>/', views.edit_siswa, name='edit_siswa'),
    path('hapus/<int:id>/', views.hapus_siswa, name='hapus_siswa'),
]
