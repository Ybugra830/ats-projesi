from django.db import models

class AtsYayinlar(models.Model):
    # SQL dosyasındaki sütunların aynısı
    user_name = models.CharField(max_length=50, verbose_name="Kullanıcı Adı")
    kisi = models.FloatField(verbose_name="Kişi Puanı")
    tane = models.FloatField(verbose_name="Adet")
    ceyreklik = models.CharField(max_length=11, null=True, blank=True, verbose_name="Çeyreklik")
    document = models.CharField(max_length=255, verbose_name="Belge Adı") # Uzunluk artırıldı

    # Diğer teknik sütunlar (Varsayılan değerler atandı)
    birim_gerekce = models.CharField(max_length=1000, null=True, blank=True)
    birim_ham_puan = models.FloatField(null=True, blank=True)
    birim_net_puan = models.FloatField(null=True, blank=True)
    kisi_ham_puan = models.FloatField(default=0)
    kisi_itiraz_gerekce = models.CharField(max_length=1000, null=True, blank=True)
    komisyon_gerekce = models.CharField(max_length=1000, null=True, blank=True)
    komisyon_ham_puan = models.FloatField(null=True, blank=True)
    komisyon_net_puan = models.FloatField(null=True, blank=True)
    olusturma_zamani = models.DateTimeField(auto_now_add=True) # Tarihi otomatik alır
    
    per_id = models.IntegerField(default=0)
    yayin_cins = models.IntegerField(default=0)
    kisi_net_puan = models.FloatField(default=0)
    basvuru_donemi = models.IntegerField(null=True, blank=True)
    

    class Meta:
        db_table = 'ats_yayinlar' # BU ÇOK ÖNEMLİ! Tablo adı SQL ile aynı olmalı.

    def __str__(self):
        return f"{self.user_name} - {self.document}"