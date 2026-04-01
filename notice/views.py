from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from .models import Notice
from .forms import NoticeForm


def notice_list(request):
    notices = Notice.objects.all()
    return render(request, 'notice/list.html', {'notices': notices})


def notice_detail(request, pk):
    notice = get_object_or_404(Notice, pk=pk)
    Notice.objects.filter(pk=pk).update(views=notice.views + 1)
    return render(request, 'notice/detail.html', {'notice': notice})


@staff_member_required
def notice_create(request):
    if request.method == 'POST':
        form = NoticeForm(request.POST)
        if form.is_valid():
            notice = form.save(commit=False)
            notice.author = request.user
            notice.save()
            messages.success(request, '공지사항이 등록되었습니다.')
            return redirect('notice:detail', pk=notice.pk)
    else:
        form = NoticeForm()
    return render(request, 'notice/form.html', {'form': form, 'action': '등록'})


@staff_member_required
def notice_edit(request, pk):
    notice = get_object_or_404(Notice, pk=pk)
    if request.method == 'POST':
        form = NoticeForm(request.POST, instance=notice)
        if form.is_valid():
            form.save()
            messages.success(request, '공지사항이 수정되었습니다.')
            return redirect('notice:detail', pk=pk)
    else:
        form = NoticeForm(instance=notice)
    return render(request, 'notice/form.html', {'form': form, 'action': '수정'})


@staff_member_required
def notice_delete(request, pk):
    notice = get_object_or_404(Notice, pk=pk)
    if request.method == 'POST':
        notice.delete()
        messages.success(request, '공지사항이 삭제되었습니다.')
        return redirect('notice:list')
    return render(request, 'notice/confirm_delete.html', {'notice': notice})
