from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from .models import Poll, PollOption, PollVote
from .forms import PollForm, PollOptionFormSet


def poll_list(request):
    polls = Poll.objects.filter(is_active=True)
    return render(request, 'vote/list.html', {'polls': polls})


def poll_detail(request, pk):
    poll = get_object_or_404(Poll, pk=pk)
    user_voted_ids = []
    if request.user.is_authenticated:
        user_voted_ids = list(
            PollVote.objects.filter(user=request.user, option__poll=poll).values_list('option_id', flat=True)
        )
    options_with_percent = []
    total = poll.total_votes()
    for option in poll.options.all():
        count = option.vote_count()
        percent = round((count / total * 100) if total > 0 else 0)
        options_with_percent.append({'option': option, 'count': count, 'percent': percent})
    return render(request, 'vote/detail.html', {
        'poll': poll,
        'options_with_percent': options_with_percent,
        'user_voted_ids': user_voted_ids,
        'total': total,
    })


@login_required
def poll_vote(request, pk):
    poll = get_object_or_404(Poll, pk=pk, is_active=True)
    if request.method == 'POST':
        already_voted = PollVote.objects.filter(user=request.user, option__poll=poll).exists()
        if already_voted and not poll.is_multiple:
            messages.warning(request, '이미 투표하셨습니다.')
            return redirect('vote:detail', pk=pk)
        option_ids = request.POST.getlist('option')
        if not option_ids:
            messages.warning(request, '선택지를 선택해주세요.')
            return redirect('vote:detail', pk=pk)
        if not poll.is_multiple:
            option_ids = [option_ids[0]]
        for option_id in option_ids:
            option = get_object_or_404(PollOption, pk=option_id, poll=poll)
            PollVote.objects.get_or_create(option=option, user=request.user)
        messages.success(request, '투표가 완료되었습니다.')
    return redirect('vote:detail', pk=pk)


@staff_member_required
def poll_create(request):
    if request.method == 'POST':
        form = PollForm(request.POST)
        formset = PollOptionFormSet(request.POST)
        if form.is_valid() and formset.is_valid():
            poll = form.save(commit=False)
            poll.author = request.user
            poll.save()
            options = formset.save(commit=False)
            for i, option in enumerate(options):
                option.poll = poll
                option.order = i
                option.save()
            messages.success(request, '투표가 등록되었습니다.')
            return redirect('vote:detail', pk=poll.pk)
    else:
        form = PollForm()
        formset = PollOptionFormSet()
    return render(request, 'vote/form.html', {'form': form, 'formset': formset})


@staff_member_required
def poll_delete(request, pk):
    poll = get_object_or_404(Poll, pk=pk)
    if request.method == 'POST':
        poll.delete()
        messages.success(request, '투표가 삭제되었습니다.')
        return redirect('vote:list')
    return render(request, 'vote/confirm_delete.html', {'poll': poll})
