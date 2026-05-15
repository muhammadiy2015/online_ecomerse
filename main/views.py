from django.shortcuts import render
from .models import *
# Create your views here.
def  About(request):
    context={
        'aboutheder':AboutHeder.objects.first(),
        'aboutheder2':AboutHeder2.objects.first(),
        'lagist':Lagis.objects.all(),
         'lagist2':Lagis2.objects.all(),
         
    }
    return render(request,'about.html',context)

def  Contact(request):
    return render(request,'contact.html')
def Airtransport(request):
    context={
        'aboutheder5':AboutHeder5.objects.first(),
        'aboutheder6':aboutheder6.objects.first(),
        'aboutheder7':aboutheder7.objects.first(),
        'kok':kok.objects.first(),
    }
    return render(request,'air-transport.html',context)

def blogfullwidth (request):
    context={
        'kok2':kok2.objects.first(),
        'kok3':kok3.objects.first(),

    }
    return render(request,'blog-fullwidth.html',context)
def blogleftsidebar(request):
    context={
    }
    return render(request,'blog-left-sidebar.html',context) 

    
def Cart(request):
    return render(request,'cart.html')

def index(request):
    context={
    'kok4':kok4.objects.first(),
    'kok5':kok5.objects.first(),
    }
    return render(request,'index.html',context)

def Shop(request):
    context={
        'kok6':kok6.objects.first(),
    }

    return render(request,'shop.html',context)  
    
def services(request):
    context={
        'kok7':kok7.objects.first(),
        'kok8':kok8.objects.all(),
    }
    return render(request,'services.html',context) 

