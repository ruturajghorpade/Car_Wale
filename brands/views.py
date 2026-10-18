from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from . import forms


@login_required
def add_brands(request):
    if not request.user.is_superuser:
        messages.error(request, "Only admin can add brands.")
        return redirect('home')

    form = forms.BrandForm(request.POST or None)

    if form.is_valid():
        form.save()
        messages.success(request, "Brand added successfully!")
        return redirect('home')

    return render(request, 'form.html', {
        'form': form,
        'title': 'Add Brand',
        'button_text': 'Add Brand',
        'button_class': 'btn-success'
    })
