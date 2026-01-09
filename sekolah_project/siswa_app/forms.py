from django import forms
from .models import Siswa

class SiswaForm(forms.ModelForm):
    class Meta:
        model = Siswa
        fields = '__all__'
        widgets = {
            'tanggal_lahir': forms.DateInput(attrs={'type': 'date', 'class':'form-control'}),
            'nama': forms.TextInput(attrs={'class':'form-control'}),
            'nis': forms.TextInput(attrs={'class':'form-control'}),
            'jenis_kelamin': forms.Select(attrs={'class':'form-select'}),
            'alamat': forms.Textarea(attrs={'class':'form-control', 'rows':3}),
            'no_telepon': forms.TextInput(attrs={'class':'form-control'}),
        }
