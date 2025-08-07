import os
from collections import defaultdict
from datetime import datetime
import shutil
import stat


# Disk alanı bilgisi almak için fonksiyon
def get_disk_usage(base_path):
    total, used, free = shutil.disk_usage(base_path)
    disk_name = os.path.splitdrive(base_path)[0]  # Dosyanın bulunduğu sürücüyü alıyoruz
    return {
        "disk": disk_name,  # Hangi diskte olduğunu belirtiyoruz
        "total": total,
        "used": used,
        "free": free
    }


# Erişim izinlerini okunabilir hale getirmek için fonksiyon
def get_permissions(file_path):
    file_stats = os.stat(file_path)
    permissions = stat.S_IMODE(file_stats.st_mode)
    perms = {
        "readable": bool(permissions & stat.S_IRUSR),
        "writable": bool(permissions & stat.S_IWUSR),
        "executable": bool(permissions & stat.S_IXUSR)
    }
    return perms


# Dizin yapısını çıkarma fonksiyonu
def list_directory_structure(base_path):
    directory_tree = {}

    for entry in os.listdir(base_path):
        entry_path = os.path.join(base_path, entry)

        if os.path.isdir(entry_path):  # Eğer klasörse
            directory_tree[entry + "/"] = {}

            # Alt klasörlerin içeriğini alalım
            subdirectory_tree = list_directory_structure(entry_path)
            directory_tree[entry + "/"] = subdirectory_tree

        else:
            file_size = os.path.getsize(entry_path)  # Dosya boyutunu al
            file_ext = os.path.splitext(entry)[-1] if "." in entry else "no_extension"

            # Eğer uzantı yoksa ekleyelim
            if file_ext not in directory_tree:
                directory_tree[file_ext] = {
                    "files": [],
                    "count": 0
                }

            # Dosyayı ilgili uzantıya göre ekle
            permissions = get_permissions(entry_path)  # Dosyanın erişim izinlerini al
            directory_tree[file_ext]["files"].append({
                "file": entry_path,
                "size": file_size,
                "permissions": permissions
            })
            directory_tree[file_ext]["count"] += 1  # Dosya sayısını artır

    return directory_tree


# JSON raporu oluşturma fonksiyonu
def create_json_report(base_path, directory_tree):
    # Raporun oluşturulma tarihini alıyoruz
    creation_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    report = {
        "creation_date": creation_date,  # Raporun oluşturulma tarihi
        "total_files": 0,
        "total_bytes": 0,
        "size_type": "bytes",
        "file_type_summary": defaultdict(lambda: {"count": 0, "size": 0}),
        "disk_usage": get_disk_usage(base_path),  # Sistem disk alanı bilgisi
        "directory_tree": {
            base_path: directory_tree
        }
    }

    # Dosyaları ve klasörleri sayma
    def count_files_and_size(tree):
        for key, value in tree.items():
            if isinstance(value, dict) and "files" in value:  # Eğer bu bir dosya türü ise
                report["total_files"] += value["count"]
                for file in value["files"]:
                    report["total_bytes"] += file["size"]
                    file_ext = os.path.splitext(file["file"])[-1]
                    report["file_type_summary"][file_ext]["count"] += 1
                    report["file_type_summary"][file_ext]["size"] += file["size"]
            elif isinstance(value, dict):  # Eğer bu bir klasörse
                count_files_and_size(value)

    # Dosyaların sayısını ve toplam boyutunu hesapla
    count_files_and_size(directory_tree)

    return report
