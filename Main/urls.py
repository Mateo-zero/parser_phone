from django.urls import path
from . import views


urlpatterns = [
    path('', views.Main_page, name='main'),
    path('parser/', views.parser_page, name='parser'),
    path('parser/run/', views.run_parser, name='run_parser'),
    path('parser/status/', views.parser_status, name='parser_status'),
]