from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import AtsYayinlar

# --- 1. GİRİŞ YAPMA (LOGIN) ---
def user_login(request):
    # Eğer kullanıcı zaten giriş yapmışsa, tekrar giriş sayfasına gitmesin, panele gitsin
    if request.user.is_authenticated:
        return redirect('index')

    if request.method == "POST":
        # Formdan gelen kullanıcı adı ve şifreyi doğrular
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user) # Oturumu açar
            return redirect('index') # Başarılıysa ana sayfaya yollar
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

# --- 2. KAYIT OLMA (REGISTER) ---
def register(request):
    # Giriş yapmış kullanıcı kayıt olamasın (İsteğe bağlı)
    if request.user.is_authenticated:
        return redirect('index')

    if request.method == "POST":
        # Yeni kullanıcı oluşturma formu
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()   # Kullanıcıyı veritabanına kaydeder
            login(request, user) # Kayıt olunca otomatik giriş de yaptırırız
            return redirect('index')
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

# --- 3. ÇIKIŞ YAPMA (LOGOUT) ---
def user_logout(request):
    logout(request) # Oturumu sonlandırır
    return redirect('login') # Giriş ekranına geri atar

# --- MEVCUT FONKSİYONLAR (Korumalı) ---

# @login_required: Bu süs (decorator), "Eğer giriş yapmamışsa bu fonksiyonu çalıştırma, 
# direkt settings.py'daki LOGIN_URL adresine gönder" demektir.
@login_required 
def index(request):
    # --- DÜZENLEME MODU KONTROLÜ ---
    # URL'de ?duzenle=5 yazıyorsa, 5 numaralı kaydı formun içine doldurmak için çekeriz.
    duzenlenecek_veri = None
    if request.GET.get('duzenle'):
        id = request.GET.get('duzenle')
        duzenlenecek_veri = get_object_or_404(AtsYayinlar, id=id)

    # --- KAYDETME VE GÜNCELLEME İŞLEMİ (POST) ---
    if request.method == "POST":
        # Formdan gelen verileri bir sözlük (dictionary) içinde topluyoruz.
        # Bu yöntem kodun daha temiz görünmesini sağlar.
        data = {
            'user_name': request.POST.get('user_name'),
            'kisi': request.POST.get('kisi'),
            'tane': request.POST.get('tane'),
            'ceyreklik': request.POST.get('ceyreklik'),
            'document': request.POST.get('document'),
            
            # --- Sayısal alanlar için özel kontrol ---
            # Eğer kutu boşsa veritabanına hata vermemesi için 'None' veya '0' gönderiyoruz.
            'birim_gerekce': request.POST.get('birim_gerekce'),
            'birim_ham_puan': request.POST.get('birim_ham_puan') or None, 
            'birim_net_puan': request.POST.get('birim_net_puan') or None,
            'kisi_ham_puan': request.POST.get('kisi_ham_puan') or 0,
            'kisi_itiraz_gerekce': request.POST.get('kisi_itiraz_gerekce'),
            'komisyon_gerekce': request.POST.get('komisyon_gerekce'),
            'komisyon_ham_puan': request.POST.get('komisyon_ham_puan') or None,
            'komisyon_net_puan': request.POST.get('komisyon_net_puan') or None,
            'per_id': request.POST.get('per_id') or 0,
            'yayin_cins': request.POST.get('yayin_cins') or 0,
            'kisi_net_puan': request.POST.get('kisi_net_puan') or 0,
            'basvuru_donemi': request.POST.get('basvuru_donemi') or None,
        }

        # Gizli input ile gelen ID'yi kontrol et
        kayit_id = request.POST.get('kayit_id')

        if kayit_id: 
            # --- GÜNCELLEME ---
            # Var olan kaydı buluyoruz
            yayin = get_object_or_404(AtsYayinlar, id=kayit_id)
            
            # setattr: Python'ın "değişken atama" fonksiyonudur.
            # data içindeki her şeyi tek tek eşleştirmek yerine döngüyle hallediyoruz.
            # yayin.user_name = data['user_name'] işlemini otomatik yapar.
            for key, value in data.items():
                setattr(yayin, key, value)
            yayin.save()
        else:
            # --- YENİ KAYIT ---
            # Kullanıcı adı varsa kaydet (Basit bir validation)
            if data['user_name']:
                # **data: Sözlüğü açarak parametre olarak gönderir.
                # Yani: AtsYayinlar.objects.create(user_name=..., kisi=...) ile aynıdır.
                AtsYayinlar.objects.create(**data)
        
        return redirect('index') # İşlem bitince temiz sayfaya dön

    # --- LİSTELEME VE SAYFALAMA ---
    # order_by('-id'): En son eklenen en üstte görünsün diye ID'ye göre tersten sıralar.
    yayin_listesi = AtsYayinlar.objects.all().order_by('-id')
    
    # Her sayfada 20 kayıt göster
    paginator = Paginator(yayin_listesi, 20) 
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'yayinlar': page_obj,          # HTML tablosuna gidecek veriler
        'edit_obj': duzenlenecek_veri  # Düzenleme formuna gidecek veriler (varsa)
    }
    return render(request, 'index.html', context)

@login_required # <-- GÜVENLİK İÇİN BUNU DA EKLEDİM!
def sil(request, id):
    yayin = get_object_or_404(AtsYayinlar, id=id)
    yayin.delete()
    return redirect('index')