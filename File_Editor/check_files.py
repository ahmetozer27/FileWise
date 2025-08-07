import json
import os
from File_Editor.create_directory import create_folder, move_file


def read_json_from_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        # Load the JSON data from the file
        json_data = json.load(file)

    # Pass the data to the processing function
    return json_data.get("directory_tree")


def check_report(report_file_path):
    report = read_json_from_file(report_file_path)

    traverse_json(report)


# Recursive function to traverse JSON data
def traverse_json(data):
    # Eğer veri bir sözlükse, anahtar-değer çiftlerini dolaş
    if isinstance(data, dict):
        for key, value in data.items():

            if key[-1] == "/":
                # print(f"\nBu key [{key}] bir klasördür.\n")

                if len(value.items()) > 1:  # sadece 1 türden dosya varsa boş yere yeni klasör açmayacak
                    for file_type in value.items():

                        # print(f"Klasörün içindekiler : {file_type[0]}")
                        # print(file_type[0])

                        if 'files' in file_type[1]:  # klasör olmamasını veya boş olmamasını kontrol ediyoruz
                            for file in file_type[1]['files']:

                                new_folder_path = os.path.dirname(file['file'])
                                folder_category = get_general_category(file_type[0])

                                new_folder_path = os.path.join(new_folder_path, folder_category)
                                new_folder_path = os.path.join(new_folder_path, file_type[0])
                                if not os.path.exists(new_folder_path):  # klasörün varlığını kontrol ediyoruz
                                    create_folder(new_folder_path)
                                move_file(file['file'], new_folder_path)

            # print(f"Key: {key}, Value: ", end="")
            traverse_json(value)  # Value'yu tekrar işle

    # Eğer veri bir listeyse, listedeki her öğeyi dolaş
    elif isinstance(data, list):
        for item in data:
            traverse_json(item)  # Listedeki her öğe için tekrar işle

    # Eğer veri ne bir sözlük ne de bir listeyse, değeri yazdır
    else:
        pass


def get_general_category(file_extension):
    # Uzantıya göre kategoriler

    categories = {
        "Documents": [".docx", ".pdf", ".txt", ".xlsx", ".csv", ".pptx", ".rtf", ".md"],
        "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".tiff", ".ico"],
        "Videos": [".mp4", ".avi", ".mkv", ".mov", ".wmv", ".flv", ".webm"],
        "Music": [".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a", ".wma"],
        "Archives": [".zip", ".rar", ".7z", ".tar", ".gz", ".iso", ".bz2"],
        "Code": [".py", ".java", ".cpp", ".c", ".js", ".html", ".css", ".ts", ".json", ".xml", ".php", ".cs", ".rb"],
        "Executables": [".exe", ".bin", ".sh", ".bat", ".apk", ".app", ".msi", ".dll"],
        "Shortcuts": [".lnk", ".url", ".desktop"],  # Kısayol uzantıları
        "Spreadsheets": [".xls", ".xlsx", ".ods"],
        "Presentations": [".ppt", ".pptx", ".odp"],
        "Fonts": [".ttf", ".otf", ".woff", ".woff2", ".eot"],
        "System Files": [".sys", ".inf", ".ini", ".log"],
        "Scripts": [".bat", ".cmd", ".ps1", ".vbs", ".ksh"],
        "Unknown": []  # Tanımlanamayan uzantılar
    }

    # Uzantıyı küçük harfe çevir
    file_extension = file_extension.lower()

    # Kategori kontrolü
    for category, extensions in categories.items():
        if file_extension in extensions:
            return category

    # Tanımlanmamış uzantılar için
    return "Unknown"
