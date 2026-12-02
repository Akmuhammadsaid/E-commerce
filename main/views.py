from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .models import *

def blank1(request):
    if request.method=="POST":
        fname = request.POST['fname']
        lname = request.POST['lname']
        phone = request.POST['phone']
        email = request.POST['email']
        blank.objects.create(fname=fname,lname=lname,phone=phone,email=email)
        
    
    return render(request,'blank.html')
  

def Index(request):
    context ={
        'catalog':category.objects.all(),
        'new':NewProducts.objects.all(),
        'newn':newwproduct.objects.all(),
        

    }
    
    return render(request,'index.html',context)

def About(request):
    
    return render(request, 'about.html')
def checkout(request):
    if request.method=="POST":
        fname = request.POST['fname']
        lname = request.POST['lname']
        email = request.POST['email']
        adress  = request.POST['adress']
        city  = request.POST['city']
        country  = request.POST['country']
        zip_Code  = request.POST['zip_Code']
        phone_Number  = request.POST['phone_Number']
        
        order_notes = request.POST['order_notes']
        Checkout.objects.create(lname=lname,fname=fname,email=email,adress=adress, city=city,country=country,zip_Code=zip_Code,phone_Number=phone_Number,order_notes=order_notes)  
    return render(request,'checkout.html')
def product(request):
    return render(request, 'product.html')



def store1(request):
    context = {
    'storeone' : store.objects.all(),
    'brandd':brand.objects.all(),
    'storetri':store3.objects.all()

}
    return render(request, 'store.html',context)
