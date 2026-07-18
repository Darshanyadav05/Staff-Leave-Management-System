from django.urls import path
from leave import views

urlpatterns = [
    path('apply_leave/',views.apply_leave,name='apply_leave'),
    path('my_leaves/',views.my_leaves,name='my_leaves'),
    path('view_leaves/',views.view_leaves,name='view_leaves'),
    path('approve_leaves/<int:id>/',views.approve_leaves,name='approve_leaves'),
    path('reject_leaves/<int:id>/',views.reject_leaves,name='reject_leaves'),
    path('staff_dashboard/', views.staff_dashboard, name='staff_dashboard')
    
    
]
