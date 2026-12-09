from django.shortcuts import render, redirect
from usuarios.forms import LoginForms, CadastroForms
from django.contrib.auth.models import User
from django.contrib import auth, messages

def login(request):
    form = LoginForms()

    if request.method == 'POST':
        form = LoginForms(request.POST)

        if form.is_valid():
            nome_login = form['nome_login'].value()
            senha = form['senha'].value()

        usuario = auth.authenticate(
            request,
            username=nome_login,
            password=senha
        )

        if usuario is not None:
            auth.login(request, usuario)
            messages.success(request, f'{nome_login} logado com sucesso!')
            return redirect('index')
        else:
            messages.error(request, 'Erro ao efetuar login :(')
            return redirect('login')

    return render(request, 'usuarios/login.html', {'form': form})

def cadastro(request):
    form = CadastroForms()

    if request.method == 'POST':
        form = CadastroForms(request.POST)

        if form.is_valid():
            if form['senha'].value() != form['senha_confirmacao'].value():
                messages.error(request, 'Atenção! As senhas NÃO são iguais.')
                return redirect('cadastro')

            nome_cadastro = form['nome_cadastro'].value()
            email = form['email'].value()
            senha = form['senha'].value()

            if User.objects.filter(username=nome_cadastro).exists(): # confere se o cadastro já existe. Fiquei na dúvida se redirecionar para a própria página de cadastro é a melhor solução. De repente notificar e redirecionar direto para o login
                messages.error(request, 'Este usuário já existe!')
                return redirect('cadastro')
            
            usuario = User.objects.create_user(
                username=nome_cadastro,
                email=email,
                password=senha
            )
            usuario.save()
            messages.success(request, 'Usuário cadastrado com sucesso! o/')
            return redirect('login')

    return render(request, 'usuarios/cadastro.html', {'form': form})

def logout(request):
    auth.logout(request)
    messages.success(request, "Bye bye!")
    return redirect('login')