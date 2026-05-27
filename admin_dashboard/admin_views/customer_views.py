from django.shortcuts import render,HttpResponse,redirect
from admin_dashboard.decorators import admin_protection
from admin_dashboard.models import Customer, NewBooking, Feedback
from django.contrib import messages







@admin_protection
def add_customer(request):

    if request.method == "POST":
        name = request.POST.get("name")
        phone = request.POST.get("phone")
        email = request.POST.get("email")
        address = request.POST.get("address")
        id_proof = request.POST.get("id_proof")
        id_number = request.POST.get("id_number")

        # ✅ SAVE DATA
        Customer.objects.create(
            name=name,
            phone=phone,
            email=email,
            address=address,
            id_proof=id_proof,
            id_number=id_number
        )

        # 🔥 IMPORTANT → redirect same page
        return redirect('add_customer')

    # ✅ TABLE DATA
    customers = Customer.objects.all().order_by('-id')

    return render(request, 'admin/customers/add_customer.html', {
        'customers': customers
    })
#------------------------------------------------------------------------------------------------------------------ 

def customer_list(request):
    customers = Customer.objects.all().order_by('-id')

    return render(request,'admin/customers/customer_list.html', {
        'customers': customers
    })

#--------------------------------------------------------------------------------------------------------------------    

def customer_history(request):
    bookings = NewBooking.objects.filter(status='completed').order_by('-id')

    return render(request, 'admin/customers/customer_history.html', {
        'bookings': bookings
    })

#----------------------------------------------------------------------------------------------------------------------
def customer_feedback(request):

    if request.method == "POST":
        Feedback.objects.create(
            name=request.POST.get("name"),
            phone=request.POST.get("phone"),
            room=request.POST.get("room"),
            rating=request.POST.get("rating"),
            message=request.POST.get("message"),
        )

    feedbacks = Feedback.objects.all().order_by('-id')

    return render(request, "admin/customers/customer_feedback.html", {
        "feedbacks": feedbacks
    })

#---------------------------------------------------------------------------------------------------------------------
