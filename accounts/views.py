from django.shortcuts import render, redirect, HttpResponse
from django.contrib.auth import authenticate, login as auth_login,logout as auth_logout
from django.contrib import messages
from admin_dashboard.models import Customer


def login(request):
    return render(request, 'admin/login.html')


def admin_login(request):
    if request.method == 'POST':
        # request get
        username = request.POST.get('username')
        password = request.POST.get('password')

        # now we are checking for username and password
        user = authenticate(request, username=username, password=password)
        print("data getting is ")

        if user is not None and user.is_staff == 1:
            auth_login(request, user)
            return redirect('admin.dashboard')

        else:
            messages.error(request, "Invalid credentials or not an admin user.")
            return redirect('admin.login')
#==========================admin logout=============================
def admin_logout(request):
    auth_logout(request)   # Django admin user logout

    messages.success(request, "Admin Logout Successfully")
    return redirect("accounts:admin_login")



#==========================USER VIEWS===============================

def register(request):
    if request.method == "POST":

        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        name = first_name + " " + last_name

        phone = request.POST.get("phone")
        email = request.POST.get("email")

        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            return render(request, "users/register.html", {"error": "Password not match"})

        if Customer.objects.filter(email=email).exists():
            return render(request, "users/register.html", {"error": "Email already exists"})

        Customer.objects.create(
            name=name,
            phone=phone,
            email=email,
            password=password
        )

        messages.success(request, "Register Success")
        return redirect("login")

    return render(request, "users/register.html")

#------------------========frontend LOGIN=======---------------------------
def user_login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            customer = Customer.objects.get(email=email, password=password)
            request.session["customer_id"] = customer.id
            return redirect("home")

        except Customer.DoesNotExist:
            return render(request, "users/login.html", {"error": "Invalid email or password"})

    return render(request, "users/login.html")

#------------========log out frontend=======---------------------------------
def logout(request):
   request.session.flush()
   messages.success(request, "Logout Success")
   return redirect("accounts:login")

 
