from django.shortcuts import render, redirect
from .models import Flor
from .forms import FlorForm

def home(request):

    if request.method == 'POST':
        form = FlorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = FlorForm()

    flores = Flor.objects.all()

    return render(request, 'home.html', {
        'form': form,
        'flores': flores
    })



# Create your views here.
