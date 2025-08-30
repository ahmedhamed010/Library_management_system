from django.shortcuts import render , redirect , get_object_or_404
from .models import *
from .forms import BookForm , CategoryForm
from django.contrib import messages

# Create your views here.

def index(request):
    if request.method == 'POST':
        add_book = BookForm(request.POST , request.FILES)
        if add_book.is_valid():
            add_book.save()
            
        add_cat = CategoryForm(request.POST)
        if add_cat.is_valid():
            add_cat.save()

    context = {
        'books' : Book.objects.all(),
        'categorys' : Category.objects.all(),
        'form' : BookForm(),
        'category_form': CategoryForm(),
        'book_count': Book.objects.filter(active=True).count(),
        'book_available': Book.objects.filter(status='available').count(),
        'book_reserved': Book.objects.filter(status='reserved').count(),
        'book_borrowed': Book.objects.filter(status='borrowed').count(),
        'book_sold': Book.objects.filter(status='sold').count(),
    }
    return render(request , 'pages/index.html' , context)


def books(request):
    if request.method == 'POST':
        add_cat = CategoryForm(request.POST)
        if add_cat.is_valid():
            add_cat.save()
    
    search = Book.objects.all()
    title = None
    if 'search_name' in request.GET:
        title = request.GET['search_name']
        if title :
            search = search.filter(title__icontains=title)
    
    context = {
        'category_form': CategoryForm(),
        'categorys' : Category.objects.all(),
        'books' : search,
    }
    return render(request , 'pages/books.html' , context)


def update_book(request , id):
    book_id = get_object_or_404(Book , id=id)
    
    if request.method == "POST":
        book_save = BookForm(request.POST , request.FILES , instance=book_id)
        if book_save.is_valid():
            book_save.save()
            next_page = request.GET.get('next')
            if next_page == "index":
                return redirect('/')
            elif next_page == "books":
                return redirect('books')
    else :
        book_save = BookForm(instance=book_id)
    context = {
        'form': book_save,
    }
    return render(request , 'pages/update.html' , context)


def delete_book(request , id):
    book = get_object_or_404(Book , id=id)
    if request.method == "POST":
        book.delete()
        messages.success(request , "Book deleted successfully.")
        next_page = request.POST.get('next')
        if next_page == "index":
            return redirect('/')
        elif next_page == "books":
            return redirect('books')
        
    return render(request , 'pages/delete.html')