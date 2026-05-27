from django.shortcuts import render, redirect
from admin_dashboard.models import HotelService

def service_management(request):

    if request.method == "POST":
        HotelService.objects.create(
            title=request.POST.get("title"),
            icon=request.POST.get("icon"),
            description=request.POST.get("description"),
            image=request.FILES.get("image"),
            status=request.POST.get("status")
        )
        return redirect("service_management")

    return render(request, "admin/services/add_service.html", {
        "services": HotelService.objects.all().order_by("-id")
    })
