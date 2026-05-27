from decimal import Decimal
from django.shortcuts import render
from django.db.models import Sum
from admin_dashboard.models import AddRoom, NewBooking, Staff, StaffSalary


def reports(request):
    total_rooms = AddRoom.objects.count()
    total_bookings = NewBooking.objects.count()
    total_staff = Staff.objects.count()

    total_revenue = NewBooking.objects.aggregate(
        total=Sum("total_amount")
    )["total"] or 0

    pending_payments = NewBooking.objects.filter(
        payment_status="pending"
    ).aggregate(
        total=Sum("total_amount")
    )["total"] or 0

    salary_expense = StaffSalary.objects.aggregate(
        total=Sum("final_salary")
    )["total"] or Decimal("0.00")

    occupied_rooms = NewBooking.objects.filter(
        status="confirmed"
    ).count()

    if total_rooms > 0:
        room_occupancy = int((occupied_rooms / total_rooms) * 100)
    else:
        room_occupancy = 0

    net_profit = Decimal(str(total_revenue)) - salary_expense

    monthly_bookings = NewBooking.objects.all().order_by("-id")[:10]

    context = {
        "total_rooms": total_rooms,
        "total_bookings": total_bookings,
        "total_staff": total_staff,
        "total_revenue": total_revenue,
        "pending_payments": pending_payments,
        "salary_expense": salary_expense,
        "room_occupancy": room_occupancy,
        "net_profit": net_profit,
        "monthly_bookings": monthly_bookings,
    }

    return render(request, "admin/reports/reports.html", context)


