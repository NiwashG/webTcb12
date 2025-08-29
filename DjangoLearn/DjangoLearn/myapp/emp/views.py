from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Emp


import csv


def emp_home(request):
    emps=Emp.objects.all()
    return render(request,"emp/home.html",{'emps':emps})

def add_emp(request):
    if request.method=="POST":
        #datafetch
        emp_name=request.POST.get('emp_name')
        emp_id=request.POST.get('emp_id')
        emp_phone=request.POST.get('emp_phone')
        emp_address=request.POST.get('emp_address') 
        emp_working=request.POST.get('emp_working') 
        emp_department=request.POST.get('emp_department') 

        #create model objcet and set the data
        
        e=Emp()
        e.name=emp_name
        e.emp_id=emp_id
        e.phone=emp_phone
        e.address=emp_address
        e.department=emp_department
        if emp_working is None:
            e.working=False
        else:
            e.working=True
        e.save()
        #prepaed msg
        #         



        print("Data is coming")
        return redirect("/emp/home/")
    return render(request,'emp/add_emp.html' )





def delete_emp(request,emp_id):
    emp=Emp.objects.get(pk=emp_id)
    emp.delete()
    # print(emp_id)
    return redirect("/emp/home/")


def update_emp(request,emp_id):
    emp=Emp.objects.get(pk=emp_id)
    return render(request, "emp/update_emp.html",{
        'emp':emp
    })



def do_update_emp(request,emp_id):
    if request.method=='POST':
        emp_name=request.POST.get("emp_name")
        emp_id_temp=request.POST.get("emp_id")
        emp_phone=request.POST.get("emp_phone")
        emp_address=request.POST.get("emp_address")
        emp_working=request.POST.get("emp_working")
        emp_department=request.POST.get("emp_department")  
    
        e=Emp.objects.get(pk=emp_id)
        e.name=emp_name
        e.emp_id=emp_id_temp
        e.phone=emp_phone
        e.address=emp_address
        e.department=emp_department
        if emp_working is None:
            e.working=False
        else:
            e.working=True

        e.save()
    return redirect("/emp/home/")


import csv
from django.http import HttpResponse
from .models import Emp  # Import the Emp model you created

def download_data(request):
    # Create the HttpResponse object with CSV header
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="employee_data.csv"'

    # Create a CSV writer
    writer = csv.writer(response)

    # Write the header row to the CSV
    writer.writerow(['Name', 'Employee ID', 'Phone', 'Feedback', 'Working', 'Department'])

    # Fetch data from the Emp model and write it row by row
    for emp in Emp.objects.all():
        writer.writerow([emp.name, emp.emp_id, emp.phone, emp.address, emp.working, emp.department])

    return response
