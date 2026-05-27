from django.shortcuts import render,HttpResponse,get_object_or_404,redirect
from admin_dashboard.decorators import admin_protection
from admin_dashboard.models import RoomType,AddRoom,NewBooking
from django.contrib import messages

# Create your views here.


@admin_protection

def room_type(request):
    context = {}
    context['room_types'] = RoomType.objects.all().order_by('-id')
    
    return render(request,'admin/rooms/room_type.html',context)
#----------------------------------------------------------------------------------------    

def room_type_store(request):
    context = {}   #variable

    if request.method == 'POST':
        name  = request.POST.get('room_type_name')
        description  = request.POST.get('description')
        # validations
        if not name:
            context['error'] = 'Name Field is Required'

        elif not description:
            context['error'] = 'Description Field is Required'

        else:
            RoomType.objects.create(
                name = name,
                description = description
            )
            context['success'] = 'Roomtype Created Successfully'

    context['room_types'] = RoomType.objects.all().order_by('-id')
    return render(request,'admin/rooms/room_type.html',context)
#---------------------------------------------------------------------------------------------    
def add_room(request):
    context = {}
    

    if request.method == 'POST':
        try:
            room_number = request.POST.get('room_number')
            room_type_id = request.POST.get('room_type')
            if not room_type_id:
                messages.error(request,"?? Room Type is required!")
                return redirect('add_room')
            room_type = RoomType.objects.get(id=room_type_id)
            adults = request.POST.get('adults')
            children = request.POST.get('children')

            # for message
            

            beds = []
            if request.POST.get('bed_single'):
                beds.append('Single')
            if request.POST.get('bed_double'):
                beds.append('Double')
            if request.POST.get('bed_triple'):
                beds.append('Triple')
            bed_type = ",".join(beds)

            facilities_list = []
            if request.POST.get('ac'):
                facilities_list.append('AC')
            if request.POST.get('non_ac'):
                facilities_list.append('Non-AC')
            if request.POST.get('tv'):
                facilities_list.append('TV')
            if request.POST.get('wifi'):
                facilities_list.append('WiFi')
            if request.POST.get('gym'):
                facilities_list.append('Gym')
            if request.POST.get('parking'):
                facilities_list.append('Parking')
            facilities = ",".join(facilities_list)

            food_list = []
            if request.POST.get('breakfast'):
                food_list.append('Breakfast')
            if request.POST.get('lunch'):
                food_list.append('Lunch')
            if request.POST.get('dinner'):
                food_list.append('Dinner')
            if request.POST.get('all_meals'):
                food_list.append('All Meals')
            food = ",".join(food_list)

            room_price = request.POST.get('room_price')
            food_price = request.POST.get('food_price')

            total_amount = 0
            if room_price and food_price:
                total_amount = int(room_price) + int(food_price)

            room_image = request.FILES.get('room_image')

            status = request.POST.get('status')
            featured = request.POST.get('featured')
            is_featured = True if featured == 'on' else False

            AddRoom.objects.create(
                room_number=room_number,
                room_type=room_type,
                adults=adults,
                children=children,
                bed_type=bed_type,
                facilities=facilities,
                food=food,
                room_price=room_price,
                food_price=food_price,
                total_amount=total_amount,
                room_image=room_image,
                featured=is_featured
                
            )

            #error_success
            messages.success(request, "? Room Added Successfully")

        except Exception as e:
            
            messages.error(request, f"? Error: {str(e)}")

        return redirect('add_room')

    context['rooms'] = AddRoom.objects.all().order_by('-id')
    room_types = RoomType.objects.all()
    rooms = AddRoom.objects.all()
    return render(request, 'admin/rooms/add_room.html',{
        'room_types': room_types,
        'rooms': rooms
    })
   
#---------------------------------------------------------------------------------------------------------------------    


def room_availability(request):
    # ✅ Available Rooms
    available_rooms = AddRoom.objects.filter(is_booked=False)

    # ❌ Booked Rooms
    booked_rooms = AddRoom.objects.filter(is_booked=True)

    # ⏳ Reserved (Pending Booking)
    reserved_bookings = NewBooking.objects.filter(status='pending')

    return render(request, 'admin/rooms/room_availability.html', {
        'available_rooms': available_rooms,
        'booked_rooms': booked_rooms,
        'reserved_bookings': reserved_bookings
    })
    

#------------------------------------------------------------------------------------------------------    

#  room_type edit button
def edit_button(request, id):

    rooms = get_object_or_404(RoomType, id=id)

    if request.method == "POST":

        name = request.POST.get('room_type_name')
        description = request.POST.get('description')

        rooms.name = name
        rooms.description = description

        rooms.save()
        return redirect('room_type')

        return HttpResponse("Room Type Updated Successfully")

    senddata = {
        "rooms": rooms
    }

    return render(request, 'admin/rooms/edit_button.html', senddata)


    # room_type delete button
def delete_button(request,id):
    rooms = get_object_or_404(RoomType, id=id)
    rooms.delete()
    
    return redirect('room_type')

#----------------------------------------------------------------------------------------------------------

#add roo edit_button

def addroom_edit_button(request, id):
    
    room = get_object_or_404(AddRoom, id=id)
    room_types = RoomType.objects.all()   #pylint:disable=no-member

    if request.method == "POST":

        room.room_number = request.POST.get('room_number')
        room.room_type_id = request.POST.get('room_type')

        room.adults = request.POST.get('adults')
        room.children = request.POST.get('children')

        room.bed_single = True if request.POST.get('bed_single') else False
        room.bed_double = True if request.POST.get('bed_double') else False
        room.bed_triple = True if request.POST.get('bed_triple') else False

        room.ac = True if request.POST.get('ac') else False
        room.non_ac = True if request.POST.get('non_ac') else False
        room.tv = True if request.POST.get('tv') else False
        room.wifi = True if request.POST.get('wifi') else False
        room.gym = True if request.POST.get('gym') else False
        room.parking = True if request.POST.get('parking') else False

        room.breakfast = True if request.POST.get('breakfast') else False
        room.lunch = True if request.POST.get('lunch') else False
        room.dinner = True if request.POST.get('dinner') else False
        room.all_meals = True if request.POST.get('all_meals') else False

      
        room_price = request.POST.get('room_price') or 0
        food_price = request.POST.get('food_price') or 0

        room.room_price = int(room_price)
        room.food_price = int(food_price)
        room.total_amount = int(room_price) + int(food_price)

        if request.FILES.get('room_image'):
            room.room_image = request.FILES.get('room_image')

        room.status = True if request.POST.get('status') else False
        room.featured = 'featured' in request.POST


        room.save()

        return redirect('add_room')

    senddata = {
        "room": room,
        "room_types": room_types  
    }
    return render(request, 'admin/rooms/addroom_edit_button.html', senddata)

#----------------------------------------------------------------------------------------------------    
# add room delete_button
def addroom_delete_button(request,id):

    room = get_object_or_404(AddRoom,id=id)

    room.delete()

    return redirect('add_room')
#---------------------------------------------------------------------------------------------    