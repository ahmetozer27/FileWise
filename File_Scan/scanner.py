import os
from File_Scan.file_utils import get_permissions
from tqdm import tqdm
from File_Scan.hasher import get_file_hash


# Dizin yapısını çıkarma fonksiyonu
def scan_directory(base_path):
    """Verilen dizindeki tüm dosya ve klasörlerin yapısını çıkarır."""
    directory_tree = {}

    # Dizin içindeki öğeleri tarama
    total_items = len(os.listdir(base_path))  # Toplam öğe sayısını alıyoruz

    with tqdm(total=total_items, desc="Scanning directory", ncols=100) as pbar:
        for entry in os.listdir(base_path):
            entry_path = os.path.join(base_path, entry)

            try:
                if os.path.isdir(entry_path):  # Eğer klasörse
                    directory_tree[entry + "/"] = {}

                    # Alt klasörlerin içeriğini alalım
                    subdirectory_tree = scan_directory(entry_path)
                    directory_tree[entry + "/"] = subdirectory_tree
                else:
                    file_size = os.path.getsize(entry_path)  # Dosya boyutunu al
                    file_ext = os.path.splitext(entry)[-1] if "." in entry else "no_extension"

                    # Dosyanın hash'ini hesapla
                    file_hash = get_file_hash(entry_path, algorithm='sha256')  # SHA256 hash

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
                        "permissions": permissions,
                        "hash": file_hash  # Hash bilgisini ekliyoruz
                    })
                    directory_tree[file_ext]["count"] += 1  # Dosya sayısını artır

                pbar.update(1)  # Her dosya ve klasör için barı güncelle

            except (PermissionError, FileNotFoundError) as e:
                # Eğer erişim engelli bir dosya ya da klasör varsa, atla ve hatayı yazdır
                print(f"Skipping {entry_path}: {str(e)}")
                continue  # Bu öğeyi atla

    return directory_tree
