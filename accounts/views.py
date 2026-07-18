from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from django.contrib.auth.models import User
from accounts.models import Profile
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.decorators import login_required

from django.contrib import messages

#to fetch current month
from django.utils import timezone

from leave.models import Leave
# Create your views here.
def home(request):
    return render(request,'home.html')

def register(request):
    if request.method == 'POST':
        username=request.POST['username']
        password=request.POST['password']
        role=request.POST['role']
        
        #check if username already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return render(request,'register.html')
        
        user=User.objects.create_user(username=username,password=password)
        
        Profile.objects.create(user=user,role=role)
        messages.success(request, "Registration sucessfull!")
        return redirect('login')
    return render(request,'register.html')


def login_view(request):
    if request.method == 'POST':
        username=request.POST['username']
        password=request.POST['password']
        user = authenticate(request, username=username,password=password)
        if user:
            login(request,user)
            if user.profile.role == 'admin':
                return redirect('admin_dashboard')
            else:
                return redirect('staff_dashboard')
        else:
            messages.error(request, "invalid username or password.")
    return render(request,'login.html')


@login_required
def admin_dashboard(request):
    if request.user.profile.role != 'admin':
        return redirect('staff_dashboard')
    
    #to count the total number of staffs
    total_staff =  Profile.objects.filter(role='staff').count()   
    
    #to count the total numbber of leave requests
    total_leaves = Leave.objects.count()  
    
    #to count the total numbber of pending leave requests
    pending_leaves = Leave.objects.filter(status='Pending').count()  
    
    #to count the total numbber of approved leave requests
    approved_leaves = Leave.objects.filter(status='Approved').count() 
    
    # Latest 5 leave requests
    recent_requests = Leave.objects.select_related('user').order_by('-id')[:3]
    
    
    #to get current month leaves
    today = timezone.now()
    this_month_leaves = Leave.objects.filter(start_date__year = today.year, 
                                             start_date__month = today.month)
    
    #to count each status
    approved_month = this_month_leaves.filter(status='Approved').count()
    pending_month = this_month_leaves.filter(status = 'Pending').count()
    rejected_month = this_month_leaves.filter(status = 'Rejected').count()
    
    total_month = this_month_leaves.count()
    
    
    #to Calculate percentages
    if total_month > 0:
        approved_percent = round((approved_month / total_month) * 100)
        pending_percent = round((pending_month / total_month) * 100)
        rejected_percent = round((rejected_month / total_month) * 100)
    else:
        approved_percent = 0
        pending_percent = 0
        rejected_percent = 0
    
    
    return render(request,'admin_dashboard.html',
                  {'total_staff':total_staff,
                  'total_leaves':total_leaves,
                  'pending_leaves':pending_leaves,
                  'approved_leaves':approved_leaves,
                  'recent_requests':recent_requests,
                  'approved_month': approved_month,
                  'pending_month': pending_month,
                  'rejected_month': rejected_month,
                  'total_month': total_month,
                  # Pass percentages to template
                  'approved_percent': approved_percent,
                  'pending_percent': pending_percent,
                  'rejected_percent': rejected_percent})



@login_required
def staff_dashboard(request):
    return render(request,'staff_dashboard.html')

@login_required
def logout_view(request):
    logout(request)
    return redirect('login')
    
    
@login_required
def manage_staff(request):
    if request.user.profile.role != 'admin':
        return redirect('staff_dashboard')
    staff_list=User.objects.filter(profile__role='staff')
    return render(request,'manage_staff.html',{'staff_list':staff_list})

@login_required
def add_staff(request):
    if request.user.profile.role != 'admin':
        return  redirect('staff_dashboard')
    
    if request.method == 'POST':
        username=request.POST['username']
        password=request.POST['password']
        
        #check if username already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return render(request, "add_staff.html")
        
        #create new user
        user=User.objects.create_user(username=username,password=password)
        
        Profile.objects.create(user=user,role='staff')
        messages.success(request, "Staff added sucessfully!")
        return redirect('manage_staff')
    return render(request, "add_staff.html")

@login_required
def edit_staff(request,id):
    if request.user.profile.role != 'admin':
        return  redirect('staff_dashboard')
    user = get_object_or_404(User, id=id)
    if request.method == 'POST':
        user.username=request.POST['username']
        user.save()
        return redirect('manage_staff')
    return render(request,'edit_staff.html',{'user':user})
    
    
@login_required
def delete_staff(request,id):
    if request.user.profile.role != 'admin':
        return redirect('staff_dashboard')
    user = get_object_or_404(User,id=id)
    user.delete()
    return redirect('manage_staff')
    