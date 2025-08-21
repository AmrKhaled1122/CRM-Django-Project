from django.shortcuts import render, redirect, get_object_or_404
from .forms import CreatUserForm, LoginForm, CreateRecordForm, UpdateRecordForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import record
from django.db.models import Q
import logging
from django.contrib import messages
# Create your views here.

def index(request):
    return render(request, 'web/index.html')



# views register
def register(request):
    if request.method =='POST':
        form = CreatUserForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'registration done successfully.')
            return redirect('login')
    else:
        form = CreatUserForm()
    context = {'form':form}
    return render(request, 'web/register.html', context)







# login user
def my_login(request):
    form = LoginForm()
    if request.method =='POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = request.POST.get('username')
            password = request.POST.get('password')

            user = authenticate(request,username=username,password=password)

            if user is not None:
                login(request, user)
                return redirect('dashboard')
    else:
        form = LoginForm()

    context = {'form':form}

    return render(request, 'web/Login.html', context)        

@login_required(login_url='login')
def dashboard(request):
    records = record.objects.all() 
    return render(request, 'web/dashboard.html', context={'record':records})



@login_required(login_url='login')
def creat_record(request):
    form = CreateRecordForm()
    if request.method == 'POST':
        form = CreateRecordForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Record created successfully.')
            return redirect('dashboard')
        
    else:
        form = CreateRecordForm()

    context ={
        'form':form
    }

    return render(request, 'web/creat-record.html', context=context)


@login_required(login_url='login')
def view_record(request, record_id):
    all_records = get_object_or_404(record, id = record_id)
    context={
        'record':all_records
    }

    return render(request, 'web/view_record.html', context)


@login_required(login_url='login')
def update_record(request, record_id):
    Record = get_object_or_404(record, id = record_id)
    form = UpdateRecordForm(instance=Record)
    if request.method == 'POST':
        form = UpdateRecordForm(request.POST, instance=Record)
        if form.is_valid():
            form.save()
            messages.success(request, 'Record updated successfully.')
            return redirect('dashboard')
        
    context = {
        'form':form
    }
    
    return render(request, 'web/update_record.html', context)
    
@login_required(login_url='login')
def delete_record(request, record_id):
    Record = get_object_or_404(record, id = record_id)
    Record.delete()
    messages.success(request, 'Record deleted successfully.')
    return redirect('dashboard')


logger=logging.getLogger(__name__)
@login_required(login_url='login')
def search(request):
    query = request.GET.get('query')
    results = []
    try:
        if query:
            results = record.objects.filter(Q(first_name__icontains=query)| Q(id__icontains=query))
    except Exception as e:
        logger.error('Error during search: %s', e)
    
    return render(request, 'web/search.html', context={'results':results, 'query':query} )


def my_logout(request):
    logout(request)
    return redirect('login')


def custom_page_not_found_view(request, exception):
    return render(request, 'web/404.html', status=404)