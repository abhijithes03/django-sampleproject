from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from .models import iron


# Create your views here.
def home(request):
    return render(request,'home.html')

def reg(request):
    if request.method=='POST':
        firname=request.POST.get('fname')
        lasname=request.POST.get('lname')
        usename=request.POST.get('uname')
        age=request.POST.get('age')
        passs=request.POST.get('pwrd')
        
        if not all([firname,lasname,usename,age,passs]):
            messages.error(request,'All fields are required')
            return redirect('reg')
        else:
            user=iron.objects.create(firstname=firname,lastname=lasname,password=passs,
                                     username=usename,age=age)
            user.save()
            messages.success(request,'registration was successfull')
            return redirect('home')
    return render(request,'reg.html')

def login(request):
    if 'uname' in request.session:
        return redirect('new')
    
    if request.method=='POST':
             usename=request.POST.get('uname')
             passs=request.POST.get('pwrd')
             try:
                 iron.objects.get(username=usename,password=passs)
                 request.session['uname']=usename
                 messages.success(request,'login was successfull')
                 return redirect('new')
             except:
                 messages.error(request,'login was failed')
                 return redirect('login')
    return render(request,'form.html') 

def new(request):
    return render(request,'new.html')

def logout(request):
    if 'uname' in request.session:
        request.session.flush()
        return redirect('home')