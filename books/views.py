from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404

from books.forms import BookForm
from books.models import Book


# Create your views here.
def book_list(request):
    books = Book.objects.all()
    context = {
        'books': books
    }
    return render(request, 'books/book_list.html', context)

def book_detail(request, pk):
    book = Book.objects.get(pk=pk)
    context = {
        'book': book
    }
    return render(request, 'books/book_detail.html', context)

def create_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("book_list")
    else:
        form = BookForm()
    context = {'form': form}
    return render(request, 'books/book_form.html', context)

def book_update(request, pk):
    book = get_object_or_404(Book, pk=pk)

    if request.method == "POST":
        form = BookForm(
            request.POST,
            request.FILES,
            instance=book,
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                "Kitob ma’lumotlari muvaffaqiyatli yangilandi.",
            )

            return redirect("book_detail", pk=book.pk)
    else:
        form = BookForm(instance=book)

    context = {
        "form": form,
        "book": book,
    }

    return render(request, "books/book_form.html", context)

def delete_book(request, pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == "POST":
        book.delete()
        return redirect("book_list")
    else:
        return render(request, "books/delete_book.html", {"book": book})
