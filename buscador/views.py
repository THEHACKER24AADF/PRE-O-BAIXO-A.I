from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import HistoricoBusca
from .servicos import procurar_e_filtrar_produtos, buscar_analise_ia


# --- Função para processar o login com e-mail ou usuário ---
def processar_login(request):
    if request.method == 'POST':
        identificador = request.POST.get('username') or request.POST.get('email')
        senha_input = request.POST.get('password')
        user = None

        if identificador and senha_input:
            # 1. Tenta autenticar direto pelo username
            user = authenticate(request, username=identificador, password=senha_input)

            # 2. Se falhar e o texto tiver '@', tenta descobrir o username pelo e-mail
            if user is None and '@' in identificador:
                user_obj = User.objects.filter(email=identificador).first()
                if user_obj:
                    user = authenticate(request, username=user_obj.username, password=senha_input)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return redirect('/')

    return redirect('/')


# --- 1. Função da Tela de Login ---
def login_view(request):
    return render(request, 'buscador/tela_de_login.html')


# --- 2. Função da Tela Principal (Busca) ---
def home(request):
    termo_busca = request.GET.get('q')
    contexto = {}

    if termo_busca:
        produtos = procurar_e_filtrar_produtos(termo_busca)
        dica_ia = buscar_analise_ia(produtos)

        # Só salvamos se realmente encontrou produtos
        if produtos:
            novo_historico = HistoricoBusca(
                termo=termo_busca.strip(),
                dica_ia=dica_ia
            )

            if request.user.is_authenticated:
                novo_historico.usuario = request.user

            novo_historico.save()

        contexto = {
            'termo_busca': termo_busca,
            'produtos': produtos,
            'dica_ia': dica_ia
        }

    return render(request, 'buscador/homee.html', contexto)


# --- 3. Histórico do Usuário ---
@login_required(login_url='login')
def historico(request):
    buscas = HistoricoBusca.objects.filter(usuario=request.user).order_by('-id')
    return render(request, 'buscador/historico.html', {'buscas': buscas})


@login_required(login_url='login')
def excluir_item_historico(request, item_id):
    if request.method == 'POST':
        item = get_object_or_404(HistoricoBusca, id=item_id, usuario=request.user)
        item.delete()
    return redirect('historico')


@login_required(login_url='login')
def limpar_historico(request):
    if request.method == 'POST':
        HistoricoBusca.objects.filter(usuario=request.user).delete()
    return redirect('historico')


# --- 4. Páginas Legais (LGPD) ---
def termos_de_uso(request):
    return render(request, 'buscador/termos_de_uso.html')


def politica_privacidade(request):
    return render(request, 'buscador/politica_privacidade.html')