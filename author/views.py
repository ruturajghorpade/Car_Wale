from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from . import forms
from cars.models import Car
from django.contrib.auth import login, logout, update_session_auth_hash
from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm, SetPasswordForm
from django.contrib import messages

from django.contrib.messages.views import SuccessMessageMixin
from django.views.generic import CreateView
from django.views import View

from django.urls import reverse_lazy
from django.contrib.auth.views import LoginView


# =====================================================
# PROFILE
# =====================================================
@login_required
def profile(request):
    bought_cars = Car.objects.filter(buyers=request.user)
    return render(request, 'profile.html', {'bought_cars': bought_cars})


@login_required
def privacy_settings(request):
    return render(request, 'profile_settings.html', {
        'title': 'Privacy Settings',
        'user': request.user
    })


# =====================================================
# SIGNUP (CBV)
# =====================================================
class UserSignUpView(SuccessMessageMixin, CreateView):
    form_class = forms.RegisterForm
    template_name = 'form.html'
    success_url = reverse_lazy('login')
    success_message = "Account created successfully"

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('home')
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Sign Up'
        context['button_text'] = 'Sign Up'
        context['button_class'] = 'btn-success'
        return context


# =====================================================
# LOGIN (CBV)
# =====================================================
class UserLoginView(SuccessMessageMixin, LoginView):
    template_name = 'form.html'

    def get_success_url(self):
        return reverse_lazy('privacy_settings')

    def form_valid(self, form):
        messages.success(self.request, 'Logged In Successfully')
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, 'Invalid username or password')
        return super().form_invalid(form)

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('home')
        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Login'
        context['button_text'] = 'Login'
        context['button_class'] = 'btn-primary'
        return context


# =====================================================
# LOGOUT (CBV — POST-safe)
# =====================================================
class UserLogoutView(View):

    def get(self, request):
        logout(request)
        messages.info(request, "Logged Out Successfully")
        return redirect('home')


# =====================================================
# PASSWORD CHANGE
# =====================================================
@login_required
def password_change(request):
    form = PasswordChangeForm(request.user)
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Your password was successfully updated!')
            return redirect('privacy_settings')
        else:
            messages.error(request, 'Please correct the error below.')
    return render(request, 'form.html', {
        'form': form,
        'title': 'Change Your Password',
        'button_text': 'Change Password',
        'button_class': 'btn-warning'
    })


@login_required
def password_change_without_old_password(request):
    form = SetPasswordForm(request.user)
    if request.method == 'POST':
        form = SetPasswordForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, 'Your password was successfully updated!')
            return redirect('privacy_settings')
        else:
            messages.error(request, 'Please correct the error below.')
    return render(request, 'form.html', {
        'form': form,
        'title': 'Change Your Password without Old Password',
        'button_text': 'Change Password',
        'button_class': 'btn-danger'
    })


# =====================================================
# EDIT PROFILE
# =====================================================
@login_required
def edit_privacy_settings(request):
    form = forms.EditProfileForm(instance=request.user)
    if request.method == 'POST':
        form = forms.EditProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            messages.success(request, 'Your user data was successfully updated.')
            form.save()
            return redirect('privacy_settings')
        else:
            messages.error(request, 'Please correct the error below.')
    return render(request, 'form.html', {
        'form': form,
        'title': 'Edit Your Profile',
        'button_text': 'Update Profile',
        'button_class': 'btn-info'
    })

