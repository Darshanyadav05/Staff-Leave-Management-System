from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from leave.models import Leave
from accounts.models import Profile
# Create your views here.
@login_required
def apply_leave(request):
    if request.method == "POST":
        Leave.objects.create(
            user = request.user,
            leave_type = request.POST['leave_type'],
            start_date = request.POST['start'],
            end_date = request.POST['end'],
            reason =request.POST['reason'],
            status='Pending' 
        )
        return redirect('staff_dashboard')
    return render(request,'apply_leave.html')

@login_required
def staff_dashboard(request):

    total_leaves = Leave.objects.filter(user=request.user).count()
    approved_leaves = Leave.objects.filter(user=request.user, status='Approved').count()
    pending_leaves = Leave.objects.filter(user=request.user, status='Pending').count()
    rejected_leaves = Leave.objects.filter(user=request.user, status='Rejected').count()


    return render(request, 'staff_dashboard.html', {
        'total_leaves': total_leaves,
        'approved_leaves': approved_leaves,
        'pending_leaves': pending_leaves,
        'rejected_leaves': rejected_leaves,
    })


@login_required
def my_leaves(request):
    leaves = Leave.objects.filter(user = request.user)
    return render(request, 'my_leaves.html',{'leaves':leaves})

@login_required
def view_leaves(request):
    if request.user.profile.role != 'admin':
        return redirect('staff_dashboard')
    leaves = Leave.objects.all()
    return render(request, 'view_leaves.html',{'leaves':leaves})

@login_required
def approve_leaves(request,id):
    if request.user.profile.role != 'admin':
        return redirect('staff_dashboard')
    leave = get_object_or_404(Leave, id=id)    #or Leave.objects.filter(id=id).update(status='approved)
    leave.status = 'Approved'
    leave.save()
    return redirect('view_leaves')

@login_required
def reject_leaves(request,id):
    if request.user.profile.role != 'admin':
        return redirect('staff_dashboard')
    leave = get_object_or_404(Leave, id=id)
    leave.status = 'Rejected'
    leave.save()
    return redirect('view_leaves')