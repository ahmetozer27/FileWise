import json


def save_report(report, file_path):
    """Oluşturulan JSON raporunu belirtilen dosyaya kaydeder."""
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(report, f, ensure_ascii=False, indent=4)
        print(f"\n> Rapor başarıyla [{file_path}] dosyasına kaydedildi.")
    except Exception as e:
        print(f"Rapor kaydedilirken bir hata oluştu: {e}")
