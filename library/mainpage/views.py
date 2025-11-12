from django.shortcuts import render, redirect, get_object_or_404
from .models import booklist
from .forms import bookform
from django.contrib.auth.decorators import login_required


# Create your views here.

@login_required(login_url='hom')


def main(request):
    books = booklist.objects.all()
    return render(request, 'main.html', {'books': books})


def add(request):
    if request.method == 'POST':
        form = bookform(request.POST or None)
        if form.is_valid():
            form.save()
            return redirect('main')
    else:
        form = bookform()
    return render(request, 'add.html', {'form': form})


def delete(request, id):
    book = get_object_or_404(booklist, id=id)
    book.delete()

    return redirect('main')


def edit(request, id):
    book = get_object_or_404(booklist, id=id)
    form = bookform(request.POST or None, instance=book)
    if form.is_valid():
        form.save()
        return redirect('main')
    return render(request, 'edit.html', {'form': form})
