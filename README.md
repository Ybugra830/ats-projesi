# 🚀 ATS - Akademik Teşvik Sistemi Paneli

Bu proje, üniversitelerdeki akademik personelin yayınlarını dijital ortamda kayıt altına alması, puanlaması ve komisyonlar tarafından değerlendirilmesi amacıyla geliştirilmiş **Django tabanlı** bir yönetim sistemidir.

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Django](https://img.shields.io/badge/Django-5.0-green?style=for-the-badge&logo=django)
![MySQL](https://img.shields.io/badge/Database-MySQL-orange?style=for-the-badge&logo=mysql)
![Frontend](https://img.shields.io/badge/Frontend-HTML%2FCSS%20(Neon)-purple?style=for-the-badge)

## 🌟 Öne Çıkan Özellikler

* **🔐 Güvenli Kimlik Doğrulama:** Django `auth` sistemi ile güvenli Kayıt Ol (Register) ve Giriş Yap (Login) işlemleri.
* **📝 Yayın Yönetimi (CRUD):** Akademik yayınların eklenmesi, düzenlenmesi ve silinmesi.
* **📊 Puanlama Algoritması:**
    * Kişi Beyanı Puanı
    * Birim Onay Puanı
    * Komisyon Nihai Puanı
* **🎨 Modern Arayüz:** Kullanıcı deneyimini artıran Neon/Dark tema tasarımı.
* **🛡️ Güvenlik:** Yetkisiz erişimleri engelleyen `@login_required` dekoratörleri ve CSRF koruması.

---

## 🛠️ Kurulum ve Çalıştırma Rehberi

Bu projeyi kendi bilgisayarınızda çalıştırmak için aşağıdaki adımları izleyebilirsiniz.

### 1. Projeyi Klonlayın
Terminali açın ve projeyi indirin:
```bash
git clone [https://github.com/KULLANICI_ADIN/ats-projesi.git](https://github.com/KULLANICI_ADIN/ats-projesi.git)
cd ats-projesi
