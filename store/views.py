from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages  
from django.core.paginator import Paginator
from .models import Product, Order

# Create your views here.

def register_user(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST.get('email')
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        # username validation
        if User.objects.filter(username=username).exists():
            return render(request, 'store/register.html', {'error': 'Username already exists!'})
        
        # email validation
        if User.objects.filter(email=email).exists():
            return render(request, 'store/register.html', {'error': 'Email already exists!'})
        
        # password verfication
        if password != confirm_password:
            return render(request, 'store/register.html', {'error': 'Passwords do not match!'})

        user = User.objects.create_user(username=username,password=password,email=email)
        login(request, user)
        messages.success(request, f'Welcome {username}! Registration successful 🎉')
        return redirect('product_list')
    return render(request,'store/register.html')

def login_user(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)

        if user:
            login(request,user)
            if user.is_superuser or user.is_staff:
                    messages.success(request, f'Welcome back, Admin {username}! 👑')
                    return redirect('/admin/')
            messages.success(request, f'Welcome back, {username}! 👋')
            return redirect('product_list')
        
        else:
            return render(request,'store/login.html',{'error': 'invalid credentials!'}) 
    return render(request,'store/login.html')           

def logout_user(request):
    is_admin = request.user.is_staff or request.user.is_superuser
    logout(request)
    if is_admin:
        return redirect('/')
    messages.info(request, 'You have been logged out successfully 👋')
    return redirect('product_list')


def product_list(request):
    query = request.GET.get('q')
    products = Product.objects.all()

    if query:
        products = products.filter(name__icontains=query)

    paginator = Paginator(products, 8)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'store/product_list.html', {
        'products': page_obj,
        'query': query,
        'page_obj': page_obj
    })


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'store/product_detail.html', {'product': product})

@login_required
def add_to_cart(request, pk):
    product = get_object_or_404(Product,pk=pk)
    order = Order(user=request.user,product = product)
    order.save()
    messages.success(request, f'✅ {product.name} added to your cart!')
    return redirect('view_orders')

@login_required
def view_orders(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'store/orders.html', {'orders': orders}) 

@login_required
def remove_from_cart(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    order.delete()
    messages.warning(request, '🗑️ Item removed from your cart.')
    return redirect('view_orders')

