from File_Scan.scanner import scan_directory
from File_Scan.reporter import create_report
from File_Scan.save_file import save_report
from File_Editor.check_files import check_report


def scan_and_process(path, output="report.json"):
    try:
        # 1. Dizin yapısını çıkaralım
        directory_tree = scan_directory(path)

        # 2. JSON raporu oluşturalım
        json_report = create_report(path, directory_tree)

        # 3. JSON dosyasına kaydetme
        save_report(json_report, output)

    except Exception as e:
        print(f"An error occurred: {e}")



if __name__ == "__main__":
    directory_path = r""

    output_file = "Outputs/report.json"

    scan_and_process(directory_path, output_file)
    check_report(output_file)
