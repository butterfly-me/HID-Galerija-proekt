from django.shortcuts import render, redirect, get_object_or_404

from GalerijaMenagement_APP.forms import IzlozbaForms
from GalerijaMenagement_APP.models import Izlozbi
from GalerijaMenagement_APP import forms


# Create your views here.
def index(request):
    izlozbi=Izlozbi.objects.all()
    return render(request,'index.html',{'izlozbi':izlozbi})

def add(request):
    if request.method=='POST':
        form=IzlozbaForms(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form=IzlozbaForms()

    return render(request,'add.html',{'form':form})

def details(request,id):
    izlozba=get_object_or_404(Izlozbi,pk=id)
    return render(request,'details.html',{'izlozba':izlozba})

