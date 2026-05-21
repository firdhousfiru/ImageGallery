from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .forms import ImageForm
from .models import Images


# Home Page
def home(request):
    return HttpResponse("welcome to my project")


# Upload Image
def upload(request):

    if request.method == 'POST':

        form = ImageForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()

        return render(request, 'success.html')

    else:

        form = ImageForm()

        return render(request, 'upload.html', {'form': form})


# Gallery Page
def gallery(request):

    data = Images.objects.all()

    return render(request, 'gallery.html', {'data': data})


# Delete Image
def delete_image(request, id):

    image = get_object_or_404(Images, id=id)

    # Delete image file from media folder
    image.img.delete()

    # Delete database record
    image.delete()

    return redirect('gallery')