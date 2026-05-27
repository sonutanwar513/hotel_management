from django.shortcuts import render, HttpResponse, redirect, get_object_or_404
from admin_dashboard.decorators import admin_protection
from admin_dashboard.models import Staff,StaffAttendance,StaffSalary
from django.db.models import Q, Count
from django.contrib import messages
from datetime import datetime
from calendar import monthrange
from decimal import Decimal



# ==========================================================
# ✅ ADD STAFF
# ==========================================================
@admin_protection
def add_staff(request):

    if request.method == "POST":

        name = request.POST.get("name")
        phone = request.POST.get("phone")
        email = request.POST.get("email")
        address = request.POST.get("address")
        role = request.POST.get("role")
        salary = request.POST.get("salary")
        joining_date = request.POST.get("joining_date")
        description = request.POST.get("description")   # ✅ NEW
        image = request.FILES.get("image")

        # ✅ BASIC VALIDATION
        if not name or not role:
            return HttpResponse("Name and Role are required ❌")

        Staff.objects.create(
            name=name,
            phone=phone,
            email=email,
            address=address,
            role=role,
            salary=salary or None,
            joining_date=joining_date or None,
            description=description,   # ✅ NEW
            image=image
        )

        return redirect('add_staff')

    staff = Staff.objects.all().order_by('-id')

    return render(request, 'admin/staff/add_staff.html', {
        'staff': staff
    })


# ==========================================================
# ❌ DELETE STAFF
# ==========================================================
@admin_protection
def delete_staff(request, id):
    staff = get_object_or_404(Staff, id=id)
    staff.delete()
    return redirect('add_staff')


# ==========================================================
# 📋 STAFF LIST + SEARCH + FILTER
# ==========================================================
@admin_protection
def staff_list(request):

    staff = Staff.objects.all().order_by('-id')

    # 🔍 SEARCH
    search = request.GET.get('search')
    if search:
        staff = staff.filter(
            Q(name__icontains=search) |
            Q(phone__icontains=search) |
            Q(role__icontains=search)
        )

    # 🎯 ROLE FILTER
    role = request.GET.get('role')
    if role:
        staff = staff.filter(role__iexact=role)   # ✅ FIX (case-insensitive)

    return render(request, 'admin/staff/staff_list.html', {
        'staff': staff
    })


# ==========================================================
# 🧩 STAFF ROLES (CARD PAGE)
# ==========================================================
@admin_protection
def staff_roles(request):
    roles = Staff.objects.values('role').annotate(total=Count('id'))

    role_data = []

    for r in roles:
        staff_sample = Staff.objects.filter(role=r['role']).first()

        role_data.append({
            'role': r['role'],
            'total': r['total'],
            'description': staff_sample.description if staff_sample else ''
        })

    return render(request, 'admin/staff/staff_roles.html', {
        'roles': role_data
    })


# ==========================================================
# 👥 STAFF BY ROLE
# ==========================================================
@admin_protection
def staff_by_role(request, role):

    staff = Staff.objects.filter(role__iexact=role)  # ✅ FIX

    return render(request, 'admin/staff/staff_list.html', {
        'staff': staff,
        'role': role
    })


# ==========================================================
# 📅 STAFF ATTENDANCE
# ==========================================================
@admin_protection

def staff_attendance(request):

    if request.method == "POST":

        staff = Staff.objects.get(id=request.POST.get("staff_id"))

        StaffAttendance.objects.create(
            Staff=staff,
            date=request.POST.get("date"),
            check_in=request.POST.get("check_in"),
            check_out=request.POST.get("check_out"),
            shift=request.POST.get("shift"),
            status=request.POST.get("status"),
            remarks=request.POST.get("remarks")
        )

        return redirect("staff_attendance")

    return render(request, "admin/staff/staff_attendance.html", {
        "attendance": StaffAttendance.objects.all().order_by("-id"),
        "staffs": Staff.objects.all()
    })
# DELETE ATTENDANCE
def delete_attendance(request, id):
    record = get_object_or_404(StaffAttendance, id=id)
    record.delete()
    return redirect('staff_attendance')
#--------------------------------------------------------------------------------------------------------------------
#===============genrate salary=============================================

def generate_salary(request):

    if request.method == "POST":

        staff = Staff.objects.get(id=request.POST.get("staff_id"))
        month = request.POST.get("month")

        fixed_salary = float(staff.salary)
        per_day = fixed_salary / 30

        year, month_num = month.split("-")
        year = int(year)          # ✅ FIX
        month_num = int(month_num)  # ✅ FIX

        attendance = StaffAttendance.objects.filter(
            Staff=staff,   # ✅ FIX (IMPORTANT)
            date__year=year,
            date__month=month_num
        )

        present = attendance.filter(status="Present").count()
        absent = attendance.filter(status="Absent").count()
        half = attendance.filter(status="Half Day").count()

        earned_from_present = present * per_day
        earned_from_half = half * (per_day / 2)

        final_salary = earned_from_present + earned_from_half
        deduction = fixed_salary - final_salary

        StaffSalary.objects.update_or_create(
            staff=staff,
            month=month,
            defaults={
                "from_date": f"{month}-01",
                "to_date": f"{month}-30",
                "fixed_salary": fixed_salary,
                "present_days": present,
                "absent_days": absent,
                "half_days": half,
                "per_day_salary": per_day,
                "deduction": deduction,
                "final_salary": final_salary
            }
        )

        messages.success(request, "Salary Updated Successfully!")
        return redirect("staff_reports")

    return redirect("staff_reports")

#=======================staff report=======================================

def staff_reports(request):
    salaries = StaffSalary.objects.all().order_by('-id')
    
    return render(request, "admin/staff/staff_reports.html", {
        "salaries": StaffSalary.objects.all().order_by("-id"),
        "staffs": Staff.objects.all()
    })


def delete_salary(request, id):
    StaffSalary.objects.get(id=id).delete()
    return redirect("staff_reports")
