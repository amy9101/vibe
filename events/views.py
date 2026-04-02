import calendar
from datetime import date
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from .models import Event
from .forms import EventForm


def calendar_view(request):
    today = date.today()
    try:
        year = int(request.GET.get('year', today.year))
        month = int(request.GET.get('month', today.month))
        if not (1 <= month <= 12):
            raise ValueError
    except (ValueError, TypeError):
        year, month = today.year, today.month

    # 이번 달 일정 (시작일 기준)
    events_qs = Event.objects.filter(
        start_date__year=year,
        start_date__month=month,
    ).order_by('start_date')

    # 날짜별 일정 매핑 (day -> list)
    events_by_day = {}
    for event in events_qs:
        d = event.start_date.day
        events_by_day.setdefault(d, []).append(event)

    # 달력 주(week) 목록
    cal_weeks = calendar.monthcalendar(year, month)

    # 이전/다음 월 계산
    if month == 1:
        prev_year, prev_month = year - 1, 12
    else:
        prev_year, prev_month = year, month - 1

    if month == 12:
        next_year, next_month = year + 1, 1
    else:
        next_year, next_month = year, month + 1

    # 선택된 날짜 (쿼리스트링 ?day=15)
    selected_day = request.GET.get('day')
    selected_events = []
    if selected_day:
        try:
            selected_day = int(selected_day)
            selected_events = events_by_day.get(selected_day, [])
        except ValueError:
            selected_day = None

    context = {
        'year': year,
        'month': month,
        'month_name': f'{year}년 {month}월',
        'cal_weeks': cal_weeks,
        'events_by_day': events_by_day,
        'today': today,
        'prev_year': prev_year,
        'prev_month': prev_month,
        'next_year': next_year,
        'next_month': next_month,
        'selected_day': selected_day,
        'selected_events': selected_events,
        'weekdays': ['월', '화', '수', '목', '금', '토', '일'],
    }
    return render(request, 'events/calendar.html', context)


def event_detail(request, pk):
    event = get_object_or_404(Event, pk=pk)
    return render(request, 'events/detail.html', {'event': event})


@staff_member_required
def event_create(request):
    initial = {}
    if request.GET.get('date'):
        initial['start_date'] = request.GET.get('date')

    if request.method == 'POST':
        form = EventForm(request.POST)
        if form.is_valid():
            event = form.save(commit=False)
            event.created_by = request.user
            event.save()
            messages.success(request, '일정이 등록되었습니다.')
            return redirect('events:detail', pk=event.pk)
    else:
        form = EventForm(initial=initial)
    return render(request, 'events/form.html', {'form': form, 'action': '등록'})


@staff_member_required
def event_edit(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == 'POST':
        form = EventForm(request.POST, instance=event)
        if form.is_valid():
            form.save()
            messages.success(request, '일정이 수정되었습니다.')
            return redirect('events:detail', pk=event.pk)
    else:
        form = EventForm(instance=event)
    return render(request, 'events/form.html', {'form': form, 'action': '수정', 'event': event})


@staff_member_required
def event_delete(request, pk):
    event = get_object_or_404(Event, pk=pk)
    if request.method == 'POST':
        year = event.start_date.year
        month = event.start_date.month
        event.delete()
        messages.success(request, '일정이 삭제되었습니다.')
        return redirect(f'/events/?year={year}&month={month}')
    return render(request, 'events/confirm_delete.html', {'event': event})
