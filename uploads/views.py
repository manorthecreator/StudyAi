from django.shortcuts import render, redirect
from .forms import UploadForm
from .models import Upload
from django.contrib.auth.decorators import login_required

# Create your views here.


@login_required
def upload_page(request):
    if request.method == "POST":
        form = UploadForm(request.POST, request.FILES)
        if form.is_valid():
            upload = form.save(commit=False)
            upload.user = request.user
            upload.save()
            return redirect("/uploads/list/")
    else:
        form = UploadForm()

    return render(request, "upload.html", {"form": form})


@login_required
def upload_list(request):
    uploads = Upload.objects.filter(user=request.user)
    return render(request, "upload_list.html", {"uploads": uploads})