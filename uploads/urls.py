from django.urls import path
from .views import upload_page, upload_list

urlpatterns = [
    path('', upload_page, name='upload'),
    path('list/', upload_list, name='upload_list'),
]