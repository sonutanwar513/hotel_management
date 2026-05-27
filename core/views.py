from django.shortcuts import render, redirect
from admin_dashboard.models import AddRoom, RoomType, NewBooking, Feedback, Staff, Customer,HotelService
from django.contrib import messages
from django.http import HttpResponse


def home(request):

    room_types = RoomType.objects.all() 
    type_id = request.GET.get('type')

    services = HotelService.objects.filter(status=True).order_by('-id')
    if type_id:
        rooms = AddRoom.objects.filter(room_type_id=type_id, featured=False)
    else:
        rooms = AddRoom.objects.filter(featured=False)

    # ✅ COUNT
    room_count = AddRoom.objects.count()
    staff_count = Staff.objects.count()
    client_count = Customer.objects.count()

    # ✅ FEEDBACK FORM
    if request.method == "POST":
        Feedback.objects.create(
            name=request.POST.get("name"),
            phone=request.POST.get("phone"),
            room=request.POST.get("room"),
            rating=request.POST.get("rating"),
            message=request.POST.get("message"),
            image=request.FILES.get("image")
        )
        return redirect('home')

    feedbacks = Feedback.objects.all().order_by('-id')[:6]

    return render(request, 'users/home.html', {
        'rooms': rooms,
        'room_types': room_types,
        'selected_type': type_id,
        'feedbacks': feedbacks,
        'services': services,

        'room_count': room_count,
        'staff_count': staff_count,
        'client_count': client_count,
    })


#------------------------------------------------------------------------------------------------------------------    

# ✅ FIXED ABOUT VIEW
def about(request):
    room_count = AddRoom.objects.count()
    staff_count = Staff.objects.count()
    client_count = Customer.objects.count()

    return render(request, 'users/about.html', {
        'room_count': room_count,
        'staff_count': staff_count,
        'client_count': client_count,
    })


#------------------------------------------------------------------------------------------------------------------    

def rooms(request):
    room_types = RoomType.objects.all()
    type_id = request.GET.get('type')

    if type_id:
        rooms = AddRoom.objects.filter(room_type_id=type_id, featured=False)
    else:
        rooms = AddRoom.objects.filter(featured=False)

    feedbacks = Feedback.objects.all().order_by('-id')[:6]

    return render(request,'users/rooms.html',{
        'rooms': rooms,
        'room_types': room_types,
        'selected_type': type_id,
        'feedbacks': feedbacks   # ✅ जरूरी
    })


#------------------------------------------------------------------------------------------------------------------    

def services(request):
    feedbacks = Feedback.objects.all().order_by('-id')[:6]
    services = HotelService.objects.filter(status=True).order_by('-id')

    return render(request, 'users/services.html', {
        'feedbacks': feedbacks,
        'services': services
    })


#------------------------------------------------------------------------------------------------------------------    

def booking(request):

    # ✅ LOGIN CHECK
    if not request.session.get('customer_id'):
        return redirect('accounts:login')

    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        checkin = request.POST.get("checkin")
        checkout = request.POST.get("checkout")
        adult = request.POST.get("adults") or "0"
        child = request.POST.get("children") or "0"
        room_id = request.POST.get("room")
        message = request.POST.get("message")
        status = request.POST.get("status") or "pending"

        room = AddRoom.objects.get(id=room_id) if room_id else None

        if room and room.is_booked:
            return HttpResponse("Room already booked ❌")

        NewBooking.objects.create(
            name=name,
            email=email,
            checkin=checkin,
            checkout=checkout,
            adult=adult,
            child=child,
            room=room,
            message=message,
            status=status,
        )

        messages.success(request, "Booking successfully done ✔")

        if room:
            room.is_booked = True
            room.save()

        return redirect('booking')

    bookings = NewBooking.objects.all().order_by('-id')
    room_types = RoomType.objects.all()
    rooms = AddRoom.objects.filter(is_booked=False)

    return render(request, "users/booking.html", {
        "bookings": bookings,
        "room_types": room_types,
        "rooms": rooms
    })