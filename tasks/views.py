from django.shortcuts import render
from . import models,forms
from django.views.generic import CreateView,UpdateView,DeleteView,DetailView,ListView
from django.urls import reverse_lazy,reverse
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin

class CreateTask(LoginRequiredMixin,CreateView):
    model = models.Task
    form_class = forms.CreateTask
    template_name = 'createTask.html'
    success_url = reverse_lazy('lists')

    def form_valid(self, form):
        form.instance.user=self.request.user
        return super().form_valid(form)


class UpdateTask(LoginRequiredMixin,UpdateView):
    model = models.Task
    form_class = forms.CreateTask
    template_name = 'updateTask.html'
    def get_success_url(self):
        return reverse('update_task',args=[self.object.pk])

    def get_queryset(self):
        return super().get_queryset().filter(
            user=self.request.user
        )

class DeleteTask(LoginRequiredMixin,DeleteView):
    model = models.Task
    template_name = 'deleteTask.html'
    success_url = reverse_lazy('lists')

    def get_queryset(self):
        return super().get_queryset().filter(
            user=self.request.user
        )

class ListTasks(LoginRequiredMixin,ListView):
    model = models.Task
    template_name = 'listTask.html'

    def get_queryset(self):
        tasks=super().get_queryset().filter(user=self.request.user)
        search=self.request.GET.get('search')
        status=self.request.GET.get('status')
        if search:
            tasks=tasks.filter(title__icontains=search)
        if status in ['1','2','3']:
            tasks=tasks.filter(status=int(status))
        return tasks



@login_required
def dashboard(request):

    tasks = models.Task.objects.filter(user=request.user)

    pending_tasks = tasks.filter(status=models.Status.pending)

    progress_tasks = tasks.filter(status=models.Status.progress)

    completed_tasks = tasks.filter(status=models.Status.completed)

    total = tasks.count()

    completed = completed_tasks.count()

    remaining = total - completed

    percentage = round(completed / total * 100) if total else 0

    return render(request, 'dashboard.html', {
        'tasks': tasks,
        'pending_tasks': pending_tasks,
        'progress_tasks': progress_tasks,
        'completed_tasks': completed_tasks,
        'remaining': remaining,
        'percentage': percentage
    })
