from django.db import models

class Siswa(models.Model):
    JENIS_KELAMIN = [
        ('L', 'Laki-laki'),
        ('P', 'Perempuan'),
    ]

    nis = models.CharField(max_length=10, unique=True, verbose_name="NIS")
    nama = models.CharField(max_length=100)
    tanggal_lahir = models.DateField()
    jenis_kelamin = models.CharField(max_length=1, choices=JENIS_KELAMIN)
    alamat = models.TextField()
    no_telepon = models.CharField(max_length=15)

    def __str__(self):
        return self.nama

    # Contoh fungsi: menghitung umur siswa
    def umur(self):
        from datetime import date
        today = date.today()
        umur = today.year - self.tanggal_lahir.year
        if (today.month, today.day) < (self.tanggal_lahir.month, self.tanggal_lahir.day):
            umur -= 1
        return umur
