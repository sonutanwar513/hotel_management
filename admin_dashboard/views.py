from django.shortcuts import render,HttpResponse
from .decorators import admin_protection
from admin_dashboard.models import NewBooking, AddRoom
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum
from django.db.models.functions import ExtractMonth

# Create your views here.


@admin_protection
def dashboard(request):
    # Top 4 Cards
    confirmed_booking_count = NewBooking.objects.filter(status="confirmed").count()
    total_rooms_count = AddRoom.objects.count()
    pending_booking_count = NewBooking.objects.filter(status="pending").count()
    cancelled_booking_count = NewBooking.objects.filter(status="cancelled").count()

    # Monthly Graph Data
    monthly_data = (
        NewBooking.objects
        .filter(status="confirmed")
        .annotate(month=ExtractMonth("checkin"))
        .values("month")
        .annotate(
            total_bookings=Count("id"),
            total_revenue=Sum("total_amount")
        )
        .order_by("month")
    )

    month_names = {
        1: "January",
        2: "February",
        3: "March",
        4: "April",
        5: "May",
        6: "June",
        7: "July",
        8: "August",
        9: "September",
        10: "October",
        11: "November",
        12: "December",
    }

    chart_labels = []
    booking_data = []
    revenue_data = []

    highest_booking_month = ""
    highest_booking_count = 0

    highest_revenue_month = ""
    highest_revenue = 0

    lowest_month = ""
    lowest_revenue = None

    for item in monthly_data:
        month = month_names.get(item["month"], "")
        bookings = item["total_bookings"]
        revenue = float(item["total_revenue"] or 0)

        chart_labels.append(month)
        booking_data.append(bookings)
        revenue_data.append(revenue)

        if bookings > highest_booking_count:
            highest_booking_count = bookings
            highest_booking_month = month

        if revenue > highest_revenue:
            highest_revenue = revenue
            highest_revenue_month = month

        if lowest_revenue is None or revenue < lowest_revenue:
            lowest_revenue = revenue
            lowest_month = month

    # Pending Payments
    pending_payment_total = (
        NewBooking.objects
        .filter(payment_status="pending")
        .aggregate(total=Sum("total_amount"))["total"] or 0
    )

    context = {
        "confirmed_booking_count": confirmed_booking_count,
        "total_rooms_count": total_rooms_count,
        "pending_booking_count": pending_booking_count,
        "cancelled_booking_count": cancelled_booking_count,

        "chart_labels": chart_labels,
        "booking_data": booking_data,
        "revenue_data": revenue_data,

        "highest_booking_month": highest_booking_month,
        "highest_booking_count": highest_booking_count,

        "highest_revenue_month": highest_revenue_month,
        "highest_revenue": highest_revenue,

        "lowest_month": lowest_month,

        "pending_payment_total": pending_payment_total,
    }

    return render(request, "admin/dashboard.html", context)