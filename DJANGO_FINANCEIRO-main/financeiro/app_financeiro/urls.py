from django.urls import path

from . import views

urlpatterns = [

    path('', views.login_view, name='login'),

    path('menu/', views.menu_view, name='menu'),

    path('logout/', views.logout_view, name='logout'),

    path(
        'listar-transacoes/',
        views.listarTransacoes,
        name='listar_transacoes'
    ),

    path(
        'adicionar-transacao/',
        views.criarTransacao,
        name='adicionar_transacao'
    ),

    path(
        'editar-transacao/<int:id>/',
        views.editarTransacao,
        name='editar_transacao'
    ),

    path(
        'deletar-transacao/<int:id>/',
        views.deletarTransacao,
        name='deletar_transacao'
    ),
]