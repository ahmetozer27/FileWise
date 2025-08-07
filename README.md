# 📁 File Structure Analyzer

Bu Python projesi, belirli bir dizin altındaki tüm dosya ve klasörleri tarar, dosyaları türlerine göre kategorize eder ve her klasör için ayrı ayrı yapılandırılmış bir JSON raporu oluşturur. Kapsamlı ve modüler mimarisi sayesinde, sistematik bir şekilde dosya yönetimi ve analizine olanak tanır.

## 🚀 Özellikler

* 📂 **Klasör seviyesini korur**: Her klasör kendi içinde analiz edilir; tüm dosyalar tek bir yerde toplanmaz.
* 🧩 **Modüler yapı**: Kod parçacıkları ayrı dosyalarda yönetilir.
* 📊 **JSON raporu oluşturur**: Tarama sonucunda raporları `.json` formatında kaydeder.
* 🧠 **Akıllı tür ayrımı**: Dosyaları uzantılarına göre gruplandırır (örn. `.txt`, `.jpg`, `.py` vs).

## 🧱 Proje Mimarisi

```
project_root/
│
├── File_Scan/
│   ├── scanner.py         # Klasör yapısını tarar
│   ├── reporter.py        # JSON raporu oluşturur
│   └── save_file.py       # Raporu dosyaya yazar
│
├── File_Editor/
│   └── check_files.py     # Raporu kontrol eder / analiz eder
│
├── Outputs/
│   └── report.json        # Çıktı olarak kaydedilen JSON raporu
│
└── main.py                # Ana çalıştırılabilir dosya
```

## 🔧 Kurulum

1. Projeyi klonlayın:

```bash
git clone https://github.com/kullaniciadi/file-structure-analyzer.git
cd file-structure-analyzer
```

2. Gerekli bağımlılıkları yükleyin:

Bu proje, yalnızca standart Python kütüphanelerini kullanır. Ekstra kurulum gerekmez.

## ⚙️ Kullanım

### Ana Dosya: `main.py`

```bash
python main.py
```

> `main.py`, belirtilen dizini tarar, JSON raporu oluşturur ve kaydeder, ardından bu raporu analiz eder.

```python
if __name__ == "__main__":
    directory_path = r"C:/.../test_klasörü"
    output_file = "Outputs/report.json"

    scan_and_process(directory_path, output_file)
    check_report(output_file)
```

## 📄 Örnek Rapor (JSON Biçimi)

```json
{
  "root": {
    "path": "C:/.../test_klasörü",
    "folders": [
      {
        "name": "subfolder1",
        "files": {
          "txt": ["a.txt", "b.txt"],
          "jpg": ["image.jpg"]
        }
      },
      {
        "name": "subfolder2",
        "files": {
          "py": ["script.py"]
        }
      }
    ]
  }
}
```

## 🔍 Modüller Hakkında

### `scanner.py`

* Verilen klasörün içeriğini tarar.
* Alt klasörleri yinelemeli olarak işler.

### `reporter.py`

* Tarama çıktısını yapılandırılmış bir JSON biçimine dönüştürür.

### `save_file.py`

* JSON içeriğini belirtilen dosyaya yazar.

### `check_files.py`

* JSON dosyasını okuyarak raporun doğruluğunu ve bütünlüğünü kontrol eder.

## 🛡️ Uyarılar

* Bu proje, yalnızca yerel dosya sistemine erişim sağlar. Uzaktan ağ paylaşımlarına erişim için genişletilmelidir.
* `scanner.py` yalnızca okunabilir dizinlerle çalışır.

## 📝 Lisans

MIT Lisansı

## 🤝 Katkıda Bulunun

Her türlü katkıya açığız! Issue oluşturabilir veya pull request gönderebilirsiniz.

---

Bu proje, klasör hiyerarşisini koruyarak akıllı bir şekilde veri analizi yapmanıza olanak tanır. Dosyaları yalnızca türlerine göre değil, aynı zamanda bulundukları konuma göre de ayırır. Bu sayede düzenli ve anlamlı raporlar üretmek mümkün olur.
