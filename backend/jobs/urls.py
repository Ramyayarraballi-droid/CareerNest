from django.urls import path
from . import views

urlpatterns = [
    path('post/', views.post_job, name='post_job'),
    path('my-jobs/', views.my_jobs, name='my_jobs'),
    path('list/', views.job_list, name='job_list'),
    path('apply/<int:job_id>/',views.apply_job,name='apply_job'),
    path('my-applications/',views.my_applications,name='my_applications'),
    path('my-applications/',views.my_applications,name='my_applications'),
    path('recruiter-applications/',views.recruiter_applications,name='recruiter_applications'),
    path('update-status/<int:application_id>/',views.update_application_status,name='update_application_status'),
    path('edit/<int:job_id>/', views.edit_job, name='edit_job'),
    path('delete/<int:job_id>/', views.delete_job, name='delete_job'),
]