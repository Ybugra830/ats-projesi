import pymysql

# 1. Kütüphane sürümü yalanı (Bunu zaten yapmıştık)
pymysql.version_info = (2, 2, 7, "final", 0)
pymysql.install_as_MySQLdb()

# 2. Veritabanı sürüm kontrolünü iptal etme (Bunu da yapmıştık)
from django.db.backends.mysql.base import DatabaseWrapper
DatabaseWrapper.check_database_version_supported = lambda self: None

# 3. YENİ EKLENEN KISIM: "RETURNING" hatasını engelleme
# Django'ya diyoruz ki: "Bu veritabanı gelişmiş INSERT özelliklerini desteklemiyor, zorlama."
from django.db.backends.mysql.features import DatabaseFeatures
DatabaseFeatures.can_return_columns_from_insert = False