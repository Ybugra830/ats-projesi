from django.contrib import admin
from .models import AtsYayinlar

@admin.register(AtsYayinlar)
class AtsYayinlarAdmin(admin.ModelAdmin):
    # Listede görünecek sütunlar
    list_display = ('user_name', 'document', 'kisi', 'tane', 'olusturma_zamani') 
    # Arama kutusu ekler
    search_fields = ('user_name', 'document')