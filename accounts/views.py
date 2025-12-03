from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout

def signup(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        # username 또는 password 가 비어있으면 오류 (회원가입 안됨)
        if not username or not password:
            return render(request, 'accounts/signup.html', {'error': '아이디와 비밀번호를 모두 입력하세요'})

        User.objects.create_user(username=username, password=password)
        return redirect('login')

    return render(request, 'accounts/signup.html')


def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('diary_list')

        return render(request, 'accounts/login.html', {'error': '로그인 실패'})

    return render(request, 'accounts/login.html')
