from django.shortcuts import render, redirect
from .forms import UserRegistrationForm
from django.contrib.auth.decorators import login_required
from .models import User
from .forms import UserProfileForm

def register(request):

    if request.method == 'POST':

        form = UserRegistrationForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('registration_success')

    else:

        form = UserRegistrationForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


def registration_success(request):

    return render(
        request,
        'accounts/success.html'
    )

@login_required
def dashboard(request):

    if request.user.role == User.Role.RECRUITER:
        return render(
            request,
            'accounts/recruiter_dashboard.html'
        )

    else:
        return render(
            request,
            'accounts/job_seeker_dashboard.html'
        )

@login_required
def edit_profile(request):

    if request.method == 'POST':

        form = UserProfileForm(
            request.POST,
            request.FILES,
            instance=request.user
        )

        if form.is_valid():
            form.save()
            return redirect('profile')

    else:

        form = UserProfileForm(
            instance=request.user
        )

    return render(
        request,
        'accounts/edit_profile.html',
        {'form': form}
    )


@login_required
def profile(request):

    return render(
        request,
        'accounts/profile.html'
    )

