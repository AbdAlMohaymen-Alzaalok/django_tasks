from django.shortcuts import render,redirect
from . import forms
from django.contrib.auth.decorators import login_required
from django.views.generic import CreateView
from django.contrib.auth import login
from django.urls import reverse

class CreateUser(CreateView):
    form_class = forms.CreateForm
    template_name = 'registration/create_user.html'

    def get_success_url(self):
        login(self.request,self.object)
        return reverse('lists')

@login_required
def edit_profile(request):
    if request.method=='POST':
        form=forms.Profile(request.POST,instance=request.user)
        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form=forms.Profile(instance=request.user)
    return render(request,'registration/profile.html',{
        'form':form
    })
