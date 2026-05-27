from django.shortcuts import render, HttpResponse, get_object_or_404, redirect
from admin_dashboard.decorators import admin_protection
from admin_dashboard.models import NewBooking, RoomType, AddRoom,Customer
from django.db import transaction
from django.contrib import messages
from datetime import date

# ---------------- NEW BOOKING ----------------


def new_booking(request):

    if request.method == "POST":

        try:
            # ✅ CUSTOMER SELECT / CREATE
            customer_id = request.POST.get("customer")
            name = request.POST.get("name")
            email = request.POST.get("email")
            phone = request.POST.get("phone")

            if customer_id:
                customer = Customer.objects.get(id=customer_id)
            else:
                if not name or not email:
                    messages.error(request, "Name & Email required ❌")
                    return redirect('new_booking')

                customer = Customer.objects.create(
                    name=name,
                    email=email
                )

            # ✅ OTHER DATA
            checkin = request.POST.get("checkin")
            checkout = request.POST.get("checkout")

            adult = request.POST.get("adult") or 0
            child = request.POST.get("child") or 0

            room_type_id = request.POST.get("room_type")
            message = request.POST.get("message")

            # ✅ ROOM TYPE SAFE FETCH
            room_type = None
            if room_type_id:
                room_type = RoomType.objects.filter(id=room_type_id).first()

            # ✅ AUTO ROOM ASSIGN
            room = None
            if room_type:
                room = AddRoom.objects.filter(
                    room_type=room_type,
                    is_booked=False
                ).first()

            # ❌ NO ROOM AVAILABLE
            if not room:
                messages.error(request, "No Room Available ❌")
                return redirect('new_booking')

            # ✅ CREATE BOOKING
            booking = NewBooking.objects.create(
                name=name,
                email=email,
                phone=phone,
                customer=customer,
                checkin=checkin,
                checkout=checkout,
                adult=adult,
                child=child,
                room_type=room_type,
                room=room,
                message=message,
                status="pending",
            )

            # ✅ MARK ROOM BOOKED
            room.is_booked = True
            room.save()

            messages.success(request, "Booking successfully done ✅")
            return redirect('new_booking')

        except Exception as e:
            messages.error(request, f"Error: {str(e)}")
            return redirect('new_booking')

    # ✅ GET REQUEST
    bookings = NewBooking.objects.all().order_by('-id')
    room_types = RoomType.objects.all()
    customers = Customer.objects.all()

    return render(request, "admin/booking/new_booking.html", {
        "bookings": bookings,
        "room_types": room_types,
        "customers": customers
    })
    
def delete_booking(request, id):
    booking = get_object_or_404(NewBooking, id=id)

    # Agar room assigned hai to usko free karo
    if booking.room:
        booking.room.is_booked = False
        booking.room.save()


    booking.delete()

    return redirect('manage_booking')


# ---------------- MANAGE ----------------
def manage_booking(request):
    bookings = NewBooking.objects.all().order_by('-id')
    room_types = RoomType.objects.all()

    # ✅ correct variables
    booking_id = request.GET.get("booking_id")
    name = request.GET.get("name")
    email = request.GET.get("email")
    room_type = request.GET.get("room_type")
    status = request.GET.get("status")

    # ✅ filtering
    if booking_id:
        bookings = bookings.filter(id=booking_id)

    if name:
        bookings = bookings.filter(name__icontains=name)

    if email:
        bookings = bookings.filter(email__icontains=email)

    if room_type:
        bookings = bookings.filter(room_type_id=room_type)

    if status:
        bookings = bookings.filter(status=status)

    return render(request, 'admin/booking/manage_booking.html', {
        'bookings': bookings,
        'room_types': room_types
    })


# ---------------- CONFIRMED ----------------
def confirmed_booking(request):
    bookings = NewBooking.objects.all().order_by('-id')
    room_type_id = request.GET.get('room_type')
    rooms = AddRoom.objects.filter(is_booked=False)

    if room_type_id:
        rooms = rooms.filter(room_type_id=room_type_id)

    room_type = RoomType.objects.all()

    if request.method == "POST":
        room_id = request.POST.get("room")
        room = AddRoom.objects.get(id=room_id) if room_id else None

        booking_id = request.POST.get("booking_id")

        
        if not booking_id:
            return redirect('confirmed_booking')

        booking = NewBooking.objects.get(id=booking_id)

        booking.room = room
        booking.room_type = room.room_type if room else None
        booking.status = request.POST.get("status")
        booking.save()

        if room:
            room.is_booked = True
            room.save()

        return redirect('confirmed_booking')

    return render(request, 'admin/booking/confirmed_booking.html', {
        'bookings': bookings,
        'rooms': rooms,
        'room_types': room_type
    })
def confirmed_delete(request, id):
    booking = get_object_or_404(NewBooking, id=id)

    # Agar room assigned hai to usko free karo
    if booking.room:
        booking.room.is_booked = False
        booking.room.save()
        booking.delete()

    return redirect('confirmed_booking')    

# ---------------- CONFIRM ACTION ----------------
def confirmed_booking_action(request, id):
    booking = get_object_or_404(NewBooking, id=id)

    if request.method == "POST":
        room_id = request.POST.get("room")

        if room_id:
            room = AddRoom.objects.get(id=room_id)

            if room.is_booked:
                return HttpResponse("Room already booked ❌")

            booking.room = room
            booking.status = "confirmed"

            room.is_booked = True
            room.save()

            booking.save()

    return redirect('confirmed_booking')


# ---------------- CANCELLED ----------------
def cancelled_booking(request):
    bookings = NewBooking.objects.all().order_by('-id')

    room_types = RoomType.objects.all()

    if request.method == "POST":
        booking_id = request.POST.get("booking_id")   

        if not booking_id:
            return redirect('cancelled_booking')

        booking = get_object_or_404(NewBooking, id=booking_id)

        booking.room_type_id = request.POST.get("room_type")
        booking.reason = request.POST.get("reason")
        booking.status = "cancelled"

        if booking.room:
            booking.room.is_booked = False
            booking.room.save()

        booking.save()

        return redirect('cancelled_booking')

    return render(request, 'admin/booking/cancelled_booking.html', {
        'bookings': bookings,
        'room_types': room_types
    })

# ---------------- CHECKOUT ----------------
def checkout_list(request):
    bookings = NewBooking.objects.filter(status='confirmed').order_by('-id')

    booking_id = request.GET.get('booking_id')
    name = request.GET.get('name')
    room = request.GET.get('room')
    checkin = request.GET.get('checkin')
    checkout = request.GET.get('checkout')

    if booking_id:
        bookings = bookings.filter(id=booking_id)

    if name:
        bookings = bookings.filter(name__icontains=name)

    if room:
        bookings = bookings.filter(room__room_number__icontains=room)

    if checkin:
        bookings = bookings.filter(checkin=checkin)

    if checkout:
        bookings = bookings.filter(checkout=checkout)

    return render(request, 'admin/booking/checkout_list.html', {
        'bookings': bookings
    })


def checkout_delete(request, id):
    booking = get_object_or_404(NewBooking, id=id)

    # ✅ actual checkout
    booking.actual_checkout = date.today()

    # ✅ room free
    if booking.room:
        booking.room.is_booked = False
        booking.room.save()

    # ✅ status update
    booking.status = "completed"
    booking.save()

    # 🔥 DIRECT PAYMENT PAGE
    return redirect('payments', id=booking.id)