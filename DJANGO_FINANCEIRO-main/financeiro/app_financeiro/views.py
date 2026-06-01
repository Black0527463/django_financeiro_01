from django.shortcuts import (
    get_object_or_404,
    redirect,
    render
)

from django.contrib.auth import (
    authenticate,
    login,
    logout
)

from django.contrib.auth.decorators import login_required

from .models import Transacao


def login_view(request):

    if request.user.is_authenticated:
        return redirect('menu')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('menu')

    return render(request, 'login.html')


@login_required
def menu_view(request):
    return render(request, 'menu.html')


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def listarTransacoes(request):

    transacoes = Transacao.objects.all().order_by('-id')

    return render(
        request,
        'listarTransacoes.html',
        {'transacoes': transacoes}
    )


@login_required
def criarTransacao(request):

    if request.method == 'POST':

        descricao = request.POST.get('descricao')
        valor = request.POST.get('valor')
        tipo = request.POST.get('tipo')
        status = request.POST.get('status')
        data_vencimento = request.POST.get('data_vencimento')
        data_pagamento = request.POST.get('data_pagamento') or None

        Transacao.objects.create(
            descricao=descricao,
            valor=valor,
            tipo=tipo,
            status=status,
            data_vencimento=data_vencimento,
            data_pagamento=data_pagamento,
        )

        return redirect('listar_transacoes')

    return render(request, 'adicionarTransacao.html')


@login_required
def editarTransacao(request, id):

    transacao = get_object_or_404(
        Transacao,
        pk=id
    )

    if request.method == 'POST':

        transacao.descricao = request.POST.get('descricao')
        transacao.valor = request.POST.get('valor')
        transacao.tipo = request.POST.get('tipo')
        transacao.status = request.POST.get('status')
        transacao.data_vencimento = request.POST.get('data_vencimento')
        transacao.data_pagamento = request.POST.get('data_pagamento') or None

        transacao.save()

        return redirect('listar_transacoes')

    return render(
        request,
        'editarTransacao.html',
        {'transacao': transacao}
    )


@login_required
def deletarTransacao(request, id):

    transacao = get_object_or_404(
        Transacao,
        pk=id
    )

    transacao.delete()

    return redirect('listar_transacoes')
