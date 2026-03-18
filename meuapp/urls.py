from django.urls import path
from .views import listar_pessoas, criar_pessoa

urlpatterns = [
    path('listar/', listar_pessoas, name = 'listar_pessoas'), # caminho onde estará o conteudo do arquivo views
    path('criar/', criar_pessoa, name = 'criar_pessoa'),
]