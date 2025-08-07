import hashlib


def get_file_hash(file_path, algorithm='sha256'):
    """Verilen dosyanın hash'ini hesaplar."""
    hash_func = hashlib.new(algorithm)

    try:
        with open(file_path, 'rb') as f:
            # Dosyayı parça parça oku
            while chunk := f.read(8192):  # 8KB'lık bloklarla oku
                hash_func.update(chunk)

        # Hash değerini döndür (hex formatında)
        return hash_func.hexdigest()

    except (PermissionError, FileNotFoundError) as e:
        print(f"Error reading file {file_path}: {str(e)}")
        return None  # Eğer dosya okunamazsa None döndür
