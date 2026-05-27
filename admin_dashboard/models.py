from django.db import models

# Create your models here.
class RoomType(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name

class AddRoom(models.Model):

    room_number = models.CharField(max_length=50,null=True)
    room_type = models.ForeignKey(RoomType,on_delete=models.CASCADE)

    adults = models.IntegerField(default=0)
    children = models.IntegerField(default=0)

    bed_type = models.CharField(max_length=100 ,null=True)
    facilities = models.TextField(null=True)
    food = models.TextField(null=True)

    room_price = models.IntegerField(default=0)
    food_price = models.IntegerField(default=0)

    total_amount = models.IntegerField(null=True, blank=True)

    room_image = models.ImageField(upload_to='rooms/', null=True, blank=True)

    featured = models.BooleanField(default=True)

    is_booked = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.room_number

#-----------------------------customer-------------------------------------
class Customer(models.Model):
    name = models.CharField(max_length=100,unique=True)
    phone = models.CharField(max_length=15)
    email = models.EmailField(unique=True)
    address = models.TextField()
    id_proof = models.CharField(max_length=100)
    id_number = models.CharField(max_length=100)
    password = models.CharField(max_length=100)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

#-----------NEW BOOKING---------------------------------------------------
class NewBooking(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15, null=True, blank=True)

    checkin = models.DateField()
    checkout = models.DateField()

    room_type = models.ForeignKey(RoomType, on_delete=models.SET_NULL, null=True, blank=True)
    room = models.ForeignKey(AddRoom, on_delete=models.SET_NULL, null=True, blank=True)

    adult = models.IntegerField()
    child = models.IntegerField()
    message = models.CharField(max_length=100, blank=True)


    status = models.CharField(max_length=20, choices=[
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('completed', 'Completed')   # ✅ ADD THIS
    ], default='pending')

    # 🔥 NEW FIELDS (must)
    actual_checkout = models.DateField(null=True, blank=True)
    payment_status = models.CharField(max_length=20, default='pending')
    total_amount = models.FloatField(default=0)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.name




#---------------------------------customer feedback--------------------------------

class Feedback(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    room = models.CharField(max_length=50)
    rating = models.IntegerField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to='feedback/', null=True, blank=True)

    def __str__(self):
        return self.name



#-----------------------------staff-------------------------------------------------------


class Staff(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15, null=True, blank=True)
    email = models.EmailField(null=True, blank=True)

    # ✅ ADDRESS
    address = models.TextField(null=True, blank=True)

    role = models.CharField(max_length=50)
    description = models.TextField(null=True, blank=True)
    salary = models.IntegerField(null=True, blank=True)
    joining_date = models.DateField(null=True, blank=True)

    # ✅ IMAGE
    image = models.ImageField(upload_to='staff/', null=True, blank=True)

    def __str__(self):
        return self.name    




#-------------------------------------------staff attendence----------------------------------------------

class StaffAttendance(models.Model):

    STATUS_CHOICES = [
        ('Present', 'Present'),
        ('Absent', 'Absent'),
        ('Half Day', 'Half Day'),
    ]

    SHIFT_CHOICES = [
        ('Morning Shift', 'Morning Shift'),
        ('Evening Shift', 'Evening Shift'),
        ('Night Shift', 'Night Shift'),
        ('Full Day', 'Full Day'),
        ('Half Day', 'Half Day'),
    ]

    Staff = models.ForeignKey(Staff, on_delete=models.CASCADE)
    date = models.DateField()
    check_in = models.TimeField(null=True, blank=True)
    check_out = models.TimeField(null=True, blank=True)
    shift = models.CharField(max_length=50, choices=SHIFT_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    remarks = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.Staff.name   # ✅ ONLY FIX


#-------------------------------------------staff salary------------------------------------------------- 


class StaffSalary(models.Model):
    staff = models.ForeignKey(Staff, on_delete=models.CASCADE)

    month = models.CharField(max_length=20)

    from_date = models.DateField()
    to_date = models.DateField()

    fixed_salary = models.DecimalField(max_digits=10, decimal_places=2)

    present_days = models.IntegerField()
    absent_days = models.IntegerField()
    half_days = models.IntegerField()

    per_day_salary = models.DecimalField(max_digits=10, decimal_places=2)
    deduction = models.DecimalField(max_digits=10, decimal_places=2)
    final_salary = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.staff.name} - {self.month}"


#-------------------------------------------add_services-------------------------------------------------

class HotelService(models.Model):
    title = models.CharField(max_length=200)
    icon = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='services/', null=True, blank=True)
    status = models.BooleanField(default=True)

    def __str__(self):
        return self.title



            




    