from django.shortcuts import render
from django.shortcuts import render, get_object_or_404, redirect
from admin_dashboard.models import NewBooking, RoomType, AddRoom
from datetime import date

def payments(request, id):
    booking = get_object_or_404(NewBooking, id=id)

    actual_checkout = booking.actual_checkout or date.today()

    days = (actual_checkout - booking.checkin).days
    if days <= 0:
        days = 1

    # ROOM
    room_price = booking.room.room_price if booking.room else 0
    room_total = days * room_price

    # FOOD
    food_price = booking.room.food_price if booking.room else 0
    food_total = days * food_price

    # FINAL BILL
    subtotal = room_total + food_total
    tax = subtotal * 0.05
    total = subtotal + tax

    # ???? MAIN LINE (ADD THIS)
    booking.total_amount = total
    booking.payment_status = "paid"
    booking.save()

    return render(request, 'admin/payments/payments.html', {
        'booking': booking,
        'days': days,
        'room_total': room_total,
        'food_total': food_total,
        'subtotal': subtotal,
        'tax': tax,
        'total': total
    }) 