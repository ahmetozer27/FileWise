from datetime import datetime


def update_sum_report(file_path, new_line):
    """
    Bir rapor dosyasını günceller, eğer yoksa oluşturur ve yeni satırı ekler.

    :param file_path: Güncellenecek dosyanın yolu
    :param new_line: Dosyaya eklenecek yeni satır
    :return: Dosyaya yazılan yeni rapor (sum_report)
    """
    try:
        creation_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        # Dosyayı 'a' modunda aç, yoksa oluştur
        with open(file_path, 'a', encoding='utf-8') as file:
            file.write(f"{new_line} ({creation_date}) \n")  # Yeni satırı dosyaya ekle

        # Yazılan içerik raporu döndür
        sum_report = f"Updated report with: {new_line}"
        print(sum_report)
        return sum_report
    except Exception as e:
        sum_report = f"An error occurred: {e}"
        print(sum_report)
        return sum_report
