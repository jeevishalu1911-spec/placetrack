from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from .models import Application
from .forms import ApplicationForm
from django.db.models import Count, Q
from django.utils import timezone


def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('application_list')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})


@login_required
def application_list(request):
    applications = Application.objects.filter(user=request.user).order_by('deadline')
    q = request.GET.get('q', '').strip()
    status = request.GET.get('status', '')

    if q:
        applications = applications.filter(Q(company__icontains=q) | Q(role__icontains=q))
    if status:
        applications = applications.filter(status=status)

    return render(request, 'tracker/application_list.html', {
        'applications': applications,
        'q': q,
        'status': status,
        'status_choices': Application.STATUS_CHOICES,
    })


@login_required
def application_create(request):
    if request.method == 'POST':
        form = ApplicationForm(request.POST)
        if form.is_valid():
            app = form.save(commit=False)
            app.user = request.user
            app.save()
            return redirect('application_list')
    else:
        form = ApplicationForm()
    return render(request, 'tracker/application_form.html', {'form': form, 'title': 'Add Application'})


@login_required
def application_update(request, pk):
    app = get_object_or_404(Application, pk=pk, user=request.user)
    if request.method == 'POST':
        form = ApplicationForm(request.POST, instance=app)
        if form.is_valid():
            form.save()
            return redirect('application_list')
    else:
        form = ApplicationForm(instance=app)
    return render(request, 'tracker/application_form.html', {'form': form, 'title': 'Edit Application'})


@login_required
def application_delete(request, pk):
    app = get_object_or_404(Application, pk=pk, user=request.user)
    if request.method == 'POST':
        app.delete()
        return redirect('application_list')
    return render(request, 'tracker/application_confirm_delete.html', {'app': app})


@login_required
def dashboard(request):
    apps = Application.objects.filter(user=request.user)
    counts = {row['status']: row['total'] for row in apps.values('status').annotate(total=Count('id'))}

    labels = [label for key, label in Application.STATUS_CHOICES]
    data = [counts.get(key, 0) for key, label in Application.STATUS_CHOICES]

    upcoming = apps.filter(deadline__gte=timezone.localdate()).order_by('deadline')[:5]

    context = {
        'total': apps.count(),
        'interviews': counts.get('interview', 0),
        'offers': counts.get('offer', 0),
        'rejected': counts.get('rejected', 0),
        'labels': labels,
        'data': data,
        'upcoming': upcoming,
    }
    return render(request, 'tracker/dashboard.html', context)    