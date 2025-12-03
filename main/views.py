from django.shortcuts import render, redirect, get_object_or_404
from .models import Diary
from django.contrib.auth.decorators import login_required

@login_required
def diary_list(request):
   diaries = Diary.objects.filter(user=request.user).order_by('-created_at')
   return render(request, 'main/list.html', {'diaries': diaries})

@login_required
def diary_detail(request, pk):
    diary = get_object_or_404(Diary, pk=pk, user=request.user)
    return render(request, 'main/detail.html', {'diary': diary})

@login_required
def diary_create(request):
    if request.method == 'POST':
        Diary.objects.create(
            user=request.user,
            title=request.POST['title'],
            content=request.POST['content'],
        )
        return redirect('diary_list')
    return render(request, 'main/create.html')

@login_required
def diary_update(request, pk):
    diary = get_object_or_404(Diary, pk=pk, user=request.user)
    if request.method == 'POST':
        diary.title = request.POST['title']
        diary.content = request.POST['content']
        diary.save()
        return redirect('diary_detail', pk=pk)
    return render(request, 'main/update.html', {'diary': diary})

@login_required
def diary_delete(request, pk):
    diary = get_object_or_404(Diary, pk=pk, user=request.user)
    diary.delete()
    return redirect('diary_list')

