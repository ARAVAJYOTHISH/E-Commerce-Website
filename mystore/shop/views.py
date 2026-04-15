from django.shortcuts import redirect, render
from django.http import HttpResponse

from .order import Order
from .product import Product
from .category import Category
from django.contrib.auth.hashers import check_password, make_password
from .customer import Customer
from django.contrib.auth import logout



# Create your views here.
def home(request):
    products=Product.objects.all()
    categories=Category.objects.all()
    categoryID=request.GET.get('category')
    if categoryID:
        products=Product.get_category_id(categoryID)
    else:
        products=Product.objects.all()
    data={'products':products,'categories':categories}
    return render(request,"index.html",data)


#signup form
def signup(request):
    if request.method=="GET":
      return render(request,"signup.html")
    else:
        fn=request.POST['fn']
        ln=request.POST['ln']
        email=request.POST['email']
        mobile=request.POST['mobile']
        password=request.POST['password']
        userdata=[fn,ln,email,mobile,password]
        print(userdata)

        uservalues={'fn':fn,'ln':ln,'email':email,'mobile':mobile,'password':password}

        #storing object
        customerdata=Customer(first_name=fn,last_name=ln,email=email,mobile=mobile,password=password)

        #validation
        error_msg=None
        success_msg=None
        if(not fn):
            error_msg="First Name should not be empty"
        elif(not ln):
            error_msg="Last Name should not be empty"
        elif(not email):
            error_msg="Email feild should not be empty"
        elif(not mobile):
            error_msg="Mobile feild should not be empty"
        elif(not password):
            error_msg="password feild should not be empty"
        elif Customer.objects.filter(email=email).exists():
            error_msg="Email already exist"
        if(not error_msg):
            customerdata.password=make_password(customerdata.password)
            success_msg="Account created successfully"
            customerdata.save()
            msg={'success':success_msg}
            return render(request,'signup.html',msg)
        else:
          msg={'error':error_msg,'value':uservalues}
          return render(request,'signup.html',msg)
        

#login page
def login(request):
    if request.method=='GET':
        return render(request,'login.html')
    else:
        email=request.POST['email']
        password=request.POST['password']
        #to check email found or not
        users=Customer.objects.filter(email=email).first()
        if users:
            #if email found check password
            check=check_password(password,users.password)
            #if password is correct
            if check:
                return redirect('/')
            else:
                error_msg="Password is invalid"
                msg={'error':error_msg}
                return render(request,'login.html',msg)
        else:
            error_msg="Email is invalid"
            msg={'error':error_msg}
            return render(request,'login.html',msg)
        
#Cart Page
def cart(request):
    cart = request.session.get('cart', {})

    products = []
    total = 0

    for product_id, qty in cart.items():
        product = Product.objects.get(id=product_id)
        product.qty = qty
        product.total = product.price * qty
        total += product.total
        products.append(product)

    return render(request, 'cart.html', {
        'products': products,
        'total': total
    })


# Add to Cart 
def add_to_cart(request, id):
    cart = request.session.get('cart', {})

    if str(id) in cart:
        cart[str(id)] += 1
    else:
        cart[str(id)] = 1

    request.session['cart'] = cart
    return redirect('cart')


# Increment quantity
def increment(request, id):
    cart = request.session.get('cart', {})
    cart[str(id)] += 1
    request.session['cart'] = cart
    return redirect('cart')


# Decrement quantity
def decrement(request, id):
    cart = request.session.get('cart', {})

    if cart[str(id)] > 1:
        cart[str(id)] -= 1
    else:
        del cart[str(id)]

    request.session['cart'] = cart
    return redirect('cart')


# Remove item
def remove(request, id):
    cart = request.session.get('cart', {})
    if str(id) in cart:
        del cart[str(id)]

    request.session['cart'] = cart
    return redirect('cart')


# Place Order
def checkout(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        address = request.POST.get('address')
        phone = request.POST.get('phone')

        cart = request.session.get('cart', {})

        for product_id, qty in cart.items():
            product = Product.objects.get(id=product_id)

            Order.objects.create(
                product=product,
                customer=name,
                quantity=qty,
                price=product.price * qty,
                address=address,
                phone=phone
            )

        request.session['cart'] = {}
        return redirect('cart')

    return render(request, 'checkout.html')

#logout page
def logout_view(request):
    logout(request)
    return render(request, 'logout.html')

#footer page
def footer(request):
    return render(request,'footer.html')
