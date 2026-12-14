from django.contrib import messages
from django.shortcuts import get_object_or_404, render, redirect
from .models import RickRollInfo
from .forms import RickRollForm
from django_ratelimit.decorators import ratelimit

# Create your views here.
@ratelimit(key='ip', rate='150/h')
def index(request):
    form = RickRollForm(request.POST, request.FILES)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Rick Roll created successfully!')

    context = {
        'form': form,
    }

    return render(request, 'generator/index.html', context)
        

# Rick roll site
def rickRoll(request, special_code):
    data = get_object_or_404(RickRollInfo, code=special_code)

    context = {
        'data': data
    }
    return render (request, 'generator/fake-link.html', context)