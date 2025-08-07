import os
import stat


# Erişim izinlerini okunabilir hale getirmek için fonksiyon
def get_permissions(file_path):
    """Verilen dosyanın erişim izinlerini kontrol eder."""
    file_stats = os.stat(file_path)
    permissions = stat.S_IMODE(file_stats.st_mode)
    perms = {
        "readable": bool(permissions & stat.S_IRUSR),
        "writable": bool(permissions & stat.S_IWUSR),
        "executable": bool(permissions & stat.S_IXUSR)
    }
    return perms
