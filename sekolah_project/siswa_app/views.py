from django.shortcuts import render, redirect, get_object_or_404
from .models import Siswa
from .forms import SiswaForm

def list_siswa(request):
    siswa_list = Siswa.objects.all()

    # Contoh percabangan: filter berdasarkan jenis kelamin
    filter_gender = request.GET.get('gender')
    if filter_gender in ['L','P']:
        siswa_list = siswa_list.filter(jenis_kelamin=filter_gender)

    return render(request, 'siswa_app/list_siswa.html', {'siswa_list': siswa_list})

def add_siswa(request):
    if request.method == 'POST':
        form = SiswaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('list_siswa')
    else:
        form = SiswaForm()
    return render(request, 'siswa_app/add_siswa.html', {'form': form})

def edit_siswa(request, id):
    siswa = get_object_or_404(Siswa, id=id)

    if request.method == 'POST':
        form = SiswaForm(request.POST, instance=siswa)
        if form.is_valid():
            form.save()
            return redirect('list_siswa')
    else:
        form = SiswaForm(instance=siswa)

    return render(request, 'siswa_app/add_siswa.html', {'form': form})


def hapus_siswa(request, id):
    siswa = get_object_or_404(Siswa, id=id)
    siswa.delete()
    return redirect('list_siswa')