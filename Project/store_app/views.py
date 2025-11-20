from django.shortcuts import render,redirect
from django.http import JsonResponse

from . models import UsersModel
from . models import ProductsModel,CartModel,OrderModel
from django.db.models import Q

from django.contrib import messages
# Create your views here.


def Home(req):
    return render(req,"client/home.html")


def Products(req):
    query = req.GET.get('q')
    if query:
        products = ProductsModel.objects.filter(
            Q(name__icontains=query) |
            Q(category__icontains=query) |
            Q(brand__icontains=query) |
            Q(price__icontains=query)
        )
    else:
        products = ProductsModel.objects.all()

    no_results = not products.exists()

    return render(req, 'client/products.html', {
        'products': products,
        'query': query,
        'no_results': no_results
    })


def MyOrders(req):
    if 'user_id' not in req.session:
        req.session['alert'] = "Please login first!"
        return redirect('login')
        
    user_id = req.session['user_id']
    orders = OrderModel.objects.filter(user_id=user_id).select_related('product')
    alert = req.session.pop('alert', '')

    return render(req, "client/myorders.html", {"orders": orders, "alert": alert})


from django.core.mail import send_mail
from django.conf import settings

def place_order(request):

    if "user_id" not in request.session:
        return redirect('login')

    user_id = request.session["user_id"]
    user = UsersModel.objects.get(id=user_id)
    cart_items = CartModel.objects.filter(user_id=user_id)

    if not cart_items.exists():
        request.session['alert'] = "Your cart is empty!"
        return redirect('cart')

    order_summary = ""
    total_amount = 0

    for item in cart_items:
        subtotal = item.product.price * item.quantity
        total_amount += subtotal
        order_summary += f"• {item.product.name} ({item.quantity} × ₹{item.product.price}) = ₹{subtotal}\n"

        # Create order entry
        OrderModel.objects.create(
            user_id=user_id,
            product=item.product,
            quantity=item.quantity,
            total_price=subtotal
        )

    
    cart_items.delete()

    
    subject = f"🛍 New Order from {user.name}"
    message = f"""
        A new order has been placed by {user.name} ({user.email})

        Order Details:
        {order_summary}

        Total Amount: ₹{total_amount}

        Shipping Address:
        {user.address}

        Contact: {user.mobile}
    """

    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,  # sender
        ['vallururamakrishna9@gmail.com'],  # admin email
        fail_silently=False,
    )

    
    request.session['alert'] = "Order placed successfully! Admin has been notified."
    return redirect('myorders')


from django.core.mail import send_mail

def ContactUs(req):
    alert=""

    if req.method == "POST":
        
        if 'user_id' not in req.session:
            req.session['alert'] = "Please login first!"
            return redirect('contact-us')

        name = req.POST.get('name')
        email = req.POST.get('email')
        message = req.POST.get('message')
        mobile = req.POST.get('mobile')

        full_message = f"""
        New Contact Form Submission:

        Name: {name}
        Email: {email}
        Mobile: {mobile}
        Message: {message}
        """

        send_mail(
            subject=f"Contact Form Message from {name}",
            message=full_message,
            from_email=email,
            recipient_list=['vallururamakrishna9@gmail.com'],  # admin email
            fail_silently=False,
        )

    
        req.session['alert'] = "Email sent successfully!"
        return redirect('contact-us')
    alert = req.session.pop('alert', '')
    return render(req, "client/contactus.html", {"alert": alert})


def Cart(req):
    if 'user_id' not in req.session:
        return redirect('login')

    user_id=req.session['user_id']
    cart_items=CartModel.objects.filter(user_id=user_id)

        # calculate subtotal for each item
    for item in cart_items:
        item.subtotal = item.product.price * item.quantity

    total_price = sum(item.subtotal for item in cart_items)


    return render(req,"client/cart.html",{'cart_items':cart_items,'total_price':total_price})

def AddToCart(req,product_id):
    alert=""
    if 'user_id' not in req.session:
        alert="Please login first!"
        return redirect("products")
    
    user_id=req.session['user_id']
    user=UsersModel.objects.get(id=user_id)
    product=ProductsModel.objects.get(id=product_id)

    cart_item, created = CartModel.objects.get_or_create(user=user, product=product)

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    req.session['alert'] = f"{product.name} added to cart!"
    return redirect("products")

def RemoveFromCart(req, cart_item_id):
    if 'user_id' not in req.session:
        return redirect('login')

    CartModel.objects.filter(id=cart_item_id).delete()
    return redirect('cart')

def Login(req):
    alert=""
    is_logged_in=False
    if req.method=="POST":
        email=req.POST.get('email').strip().lower()
        password=req.POST.get('password').strip()
        
        user=UsersModel.objects.filter(email=email,password=password).first()

        if user:
            alert = "Login successful!"
            req.session['user_id'] = user.id
            req.session['user_name'] = user.name
            is_logged_in=True
            return render(req,"client/login.html",{"alert":alert,"is_logged_in":is_logged_in})
        else:
            alert = "Invalid email or password!"

        
    return render(req,"client/login.html",{"alert":alert})

def Logout(req):
    req.session.flush()
    return redirect('login')

def Register(req):
    alert = ""
    redirect_to_login=False
    if req.method == "POST":
        name = req.POST.get('name').strip()
        email = req.POST.get('email').strip()
        password = req.POST.get('password').strip()
        mobile = req.POST.get('mobile').strip()
        address = req.POST.get('address').strip()

        if UsersModel.objects.filter(email=email).exists():
            alert = "Email already registered!"
        else:
            user = UsersModel(name=name, email=email, password=password, mobile=mobile, address=address)
            user.save()
            alert = "Registered successfully!"
            redirect_to_login=True
            return render(req, "client/register.html", {"alert": alert,"redirect_to_login":redirect_to_login})
    return render(req, "client/register.html", {"alert": alert})


from django.shortcuts import  get_object_or_404
def update_cart_quantity(request, item_id):
    if request.method == 'POST':
        item = get_object_or_404(CartModel, id=item_id)
        quantity = int(request.POST.get('quantity', 1))
        item.quantity = quantity
        item.save()
    return redirect('cart')



from .models import ReviewModel

def ProductReview(request, product_id):
    product = ProductsModel.objects.get(id=product_id)
    reviews = ReviewModel.objects.filter(product=product).select_related('user').order_by('-created_at')

    if request.method == "POST":
        if 'user_id' not in request.session:
            request.session['alert'] = "Please login to write a review!"
            return redirect('login')

        user_id = request.session['user_id']
        rating = int(request.POST.get('rating', 5))
        comment = request.POST.get('comment', '').strip()

        # Create new review
        ReviewModel.objects.create(
            user_id=user_id,
            product=product,
            rating=rating,
            comment=comment
        )

        request.session['alert'] = "Review added successfully!"
        return redirect('product_review', product_id=product.id)

    alert = request.session.pop('alert', '')

    return render(request, 'client/product_review.html', {
        'product': product,
        'reviews': reviews,
        'alert': alert
    })




