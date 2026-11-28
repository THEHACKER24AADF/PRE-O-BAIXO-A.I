from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('processar-login/', views.processar_login, name='processar_login'),
    path('home/', views.home, name='home'),
    path('historico/', views.historico, name='historico'),
    path('historico/excluir/<int:item_id>/', views.excluir_item_historico, name='excluir_item_historico'),
    path('historico/limpar/', views.limpar_historico, name='limpar_historico'),
    path('termos-de-uso/', views.termos_de_uso, name='termos_de_uso'),
    path('politica-de-privacidade/', views.politica_privacidade, name='politica_privacidade'),
]