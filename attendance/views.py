from django.shortcuts import render, redirect
from .models import Attendance
from users.models import Child
from datetime import date

def attendance_home(request):
    children = Child.objects.all()
    
    if request.method == 'POST':
        for child in children:
            status = request.POST.get(f'status_{child.id}')
            Attendance.objects.create(child=child, date=date.today(), status=status)
        return redirect('attendance')
    
    return render(request, 'attendance.html', {'children': children})


