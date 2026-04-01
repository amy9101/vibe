from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.http import JsonResponse
from .models import Event
from .forms import EventForm


def schedule_view(request):
    return render(request, 'schedule/index.html')


def event_list_json(request):
    events = Event.objects.all()
    data = [
        {
            'id': e.pk,
            'title': e.title,
            'start': e.start_date.isoformat(),
            'end': e.end_date.isoformat(),
            'color': e.color,
            'description': e.description,
        }
        for e in events
    ]
    return JsonResponse(data, safe=False)


@staff_member_required
def event_create(request):
    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            event = form.save(commit=False)
            event.author = request.user
            event.save()
            messages.success(request, '일정이 등록되었습니다.')
            return redirect('schedule:index')
    else:
        form = EventForm()
    return render(request, 'schedule/form.html', {'form': form, 'action': '등록'})


@staff_member_required
def event_edit(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == 'POST':
        form = EventForm(request.POST, instance=event)
        if form.is_valid():
            form.save()
            messages.success(request, '일정이 수정되었습니다.')
            return redirect('schedule:index')
    else:
        form = EventForm(instance=event)
    return render(request, 'schedule/form.html', {'form': form, 'action': '수정'})


@staff_member_required
def event_delete(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == 'POST':
        event.delete()
        messages.success(request, '일정이 삭제되었습니다.')
    return redirect('schedule:index')
