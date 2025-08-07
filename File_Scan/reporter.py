import os
from datetime import datetime
from collections import defaultdict
from tqdm import tqdm
from File_Scan.disk_utils import get_disk_usage


# Dosyaların sayısını ve toplam boyutunu hesaplama fonksiyonu
def count_files_and_size(tree, report):
    """Dizin yapısındaki dosyaların boyutlarını ve sayısını hesaplar."""
    # Ana bar'ı burada başlatıyoruz, tek bir ilerleme çubuğu kullanılacak.
    total_items = sum(1 for _ in tree.items())  # Toplam öğe sayısını hesaplayalım
    with tqdm(total=total_items, desc="Counting files and sizes", ncols=100) as pbar:
        for key, value in tree.items():
            if isinstance(value, dict) and "files" in value:  # Eğer bu bir dosya türü ise
                report["total_files"] += value["count"]
                for file in value["files"]:
                    report["total_bytes"] += file["size"]
                    file_ext = os.path.splitext(file["file"])[-1]
                    report["file_type_summary"][file_ext]["count"] += 1
                    report["file_type_summary"][file_ext]["size"] += file["size"]
                pbar.update(1)  # Bar'ı bir kez güncelliyoruz
            elif isinstance(value, dict):  # Eğer bu bir klasörse
                count_files_and_size(value, report)
                pbar.update(1)  # Bar'ı bir kez güncelliyoruz


# JSON raporu oluşturma fonksiyonu
def create_report(base_path, directory_tree):
    """Dizin yapısına göre JSON raporunu oluşturur."""
    # Raporun oluşturulma tarihini alıyoruz
    creation_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    base_path = base_path + "/"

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

    # Dosyaların sayısını ve toplam boyutunu hesapla - toplam dosya sayısını,
    # hangi türde ne kadar olduğunu ve toplam dosya boyutunu dönderiyor,file summaryi dekendisi ayarlıyor
    count_files_and_size(directory_tree, report)

    return report
