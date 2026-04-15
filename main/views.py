from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt

def home(request):
    return render(request, 'base.html')  

def notifications_view(request):
    return render(request, 'notifications.html')

def cooked_portions_view(request):
    return render(request, 'cooked_portions.html')

def products_view(request):
    return render(request, 'products.html')

def reserve_view(request):
    return render(request, 'reserve.html')

def contact_view(request):
    return render(request, 'contact.html')



def contact_send(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        

        
        return redirect('thank_you')  

    
    return render(request, 'contact.html')


def thank_you_view(request):
    return render(request, 'thank_you.html')

def dashboard_view(request):
   
    context = {
        'total_users': 150,
        'total_products': 120,
        'orders_today': 35,
    }
    return render(request, 'dashboard.html', context)




