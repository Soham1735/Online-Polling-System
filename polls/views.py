from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse, HttpResponseBadRequest
from django.views.decorators.http import require_POST
from .models import Poll, Choice, Vote


def poll_list(request):
    polls = Poll.objects.order_by('-created_at')
    return render(request, 'polls/list.html', {'polls': polls})


def poll_detail(request, poll_id):
    poll = get_object_or_404(Poll, pk=poll_id)
    return render(request, 'polls/detail.html', {'poll': poll})


@require_POST
def api_vote(request, poll_id):
    poll = get_object_or_404(Poll, pk=poll_id)
    choice_id = request.POST.get('choice')
    if not choice_id:
        return HttpResponseBadRequest("Missing choice")

    try:
        choice = poll.choices.get(pk=choice_id)
    except Choice.DoesNotExist:
        return HttpResponseBadRequest("Invalid choice")

    # ✅ Correct IP retrieval
    ip = getattr(request, 'client_ip', None)
    if not ip:
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')

    if Vote.objects.filter(poll=poll, ip_address=ip).exists():
        return JsonResponse({'error': 'Already voted'}, status=403)

    # Save the vote
    Vote.objects.create(poll=poll, choice=choice, ip_address=ip)
    choice.votes += 1
    choice.save()

    return JsonResponse({'success': True})


def api_results(request, poll_id):
    poll = get_object_or_404(Poll, pk=poll_id)
    choices = list(poll.choices.values('id', 'text', 'votes'))
    total_votes = sum(c['votes'] for c in choices)
    return JsonResponse({'choices': choices, 'total_votes': total_votes})
