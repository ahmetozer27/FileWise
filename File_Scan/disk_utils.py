import os
import shutil


# Disk alanı bilgisi almak için fonksiyon
def get_disk_usage(base_path):
    """

    Verilen dizin yoluna göre disk kullanım bilgisini döndürür.

    """

    total, used, free = shutil.disk_usage(base_path)
    disk_name = os.path.splitdrive(base_path)[0]  # Dosyanın bulunduğu sürücüyü alıyoruz
    return {
        "disk": disk_name,  # Hangi diskte olduğunu belirtiyoruz
        "total": total,
        "used": used,
        "free": free
    }
