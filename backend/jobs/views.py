from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import Job
from .forms import JobForm


@login_required
def post_job(request):

    if request.user.role != 'recruiter':
        return HttpResponseForbidden(
            "Only recruiters can post jobs."
        )

    if request.method == 'POST':
        form = JobForm(request.POST)

        if form.is_valid():
            job = form.save(commit=False)
            job.recruiter = request.user
            job.save()

            return redirect('my_jobs')

    else:
        form = JobForm()

    return render(
        request,
        'jobs/post_job.html',
        {'form': form}
    )
def my_jobs(request):
    jobs = Job.objects.filter(recruiter=request.user)
    return render(request,'jobs/my_jobs.html',{'jobs': jobs})

def job_list(request):

    from django.db.models import Q

    jobs = Job.objects.all().order_by('-id')

    search_query = request.GET.get('search', '').strip()
    location = request.GET.get('location', '').strip()
    company = request.GET.get('company', '').strip()
    min_salary = request.GET.get('min_salary', '').strip()
    max_salary = request.GET.get('max_salary', '').strip()

    # Search jobs
    if search_query:
        jobs = jobs.filter(
            Q(title__icontains=search_query) |
            Q(company_name__icontains=search_query) |
            Q(location__icontains=search_query)
        )

    # Filter by location
    if location:
        jobs = jobs.filter(location__icontains=location)

    # Filter by company
    if company:
        jobs = jobs.filter(company_name__icontains=company)

    # Filter by minimum salary
    if min_salary:
        jobs = jobs.filter(salary__gte=min_salary)

    # Filter by maximum salary
    if max_salary:
        jobs = jobs.filter(salary__lte=max_salary)

    # Find jobs already applied for
    applied_job_ids = []

    if request.user.is_authenticated and request.user.role == 'job_seeker':

        applied_job_ids = Application.objects.filter(
            applicant=request.user
        ).values_list('job_id', flat=True)

        applied_job_ids = list(applied_job_ids)

    context = {
        'jobs': jobs,
        'search_query': search_query,
        'location': location,
        'company': company,
        'min_salary': min_salary,
        'max_salary': max_salary,
        'applied_job_ids': applied_job_ids,
    }

    return render(request, 'jobs/job_list.html', context)


@login_required
def apply_job(request, job_id):

    if request.user.role != 'job_seeker':
        return HttpResponseForbidden(
            "Only job seekers can apply for jobs."
        )

    if request.method != 'POST':
        return redirect('job_list')

    job = get_object_or_404(Job, id=job_id)

    application, created = Application.objects.get_or_create(
        job=job,
        applicant=request.user
    )

    return redirect('job_list')

@login_required
def my_applications(request):

    if request.user.role != 'job_seeker':
        return HttpResponseForbidden(
            "Only job seekers can view applications."
        )

    applications = Application.objects.filter(
        applicant=request.user
    ).select_related('job').order_by('-applied_at')

    return render(
        request,
        'jobs/my_applications.html',
        {'applications': applications}
    )

from .models import Application

def my_applications(request):
    applications = Application.objects.filter(
        applicant=request.user
    ).select_related('job').order_by('-applied_at')

    return render(
        request,
        'jobs/my_applications.html',
        {'applications': applications}
    )

@login_required
def recruiter_applications(request):

    if request.user.role != 'recruiter':
        return HttpResponseForbidden("Only recruiters can view applicants.")

    applications = Application.objects.filter(
        job__recruiter=request.user
    ).select_related('job', 'applicant').order_by('-applied_at')

    return render(
        request,
        'jobs/recruiter_applications.html',
        {'applications': applications}
    )

@login_required
def update_application_status(request, application_id):

    if request.user.role != 'recruiter':
        return HttpResponseForbidden("Access denied")

    application = get_object_or_404(
        Application,
        id=application_id,
        job__recruiter=request.user
    )

    if request.method == 'POST':
        status = request.POST.get('status')

        if status in ['Accepted', 'Rejected']:
            application.status = status
            application.save()

    return redirect('recruiter_applications')


# 8. Recruiter - Edit Posted Jobs

@login_required
def edit_job(request, job_id):

    if request.user.role != 'recruiter':
        return HttpResponseForbidden("Access denied.")

    job = get_object_or_404(
        Job,
        id=job_id,
        recruiter=request.user
    )

    if request.method == 'POST':
        form = JobForm(request.POST, instance=job)

        if form.is_valid():
            form.save()
            return redirect('my_jobs')

    else:
        form = JobForm(instance=job)

    return render(
        request,
        'jobs/edit_job.html',
        {'form': form, 'job': job}
    )


# 9. Recruiter - Delete Posted Jobs

@login_required
def delete_job(request, job_id):

    if request.user.role != 'recruiter':
        return HttpResponseForbidden("Access denied.")

    job = get_object_or_404(
        Job,
        id=job_id,
        recruiter=request.user
    )

    if request.method == 'POST':
        job.delete()
        return redirect('my_jobs')

    return render(
        request,
        'jobs/delete_job.html',
        {'job': job}
    )