import sys
import os
from pathlib import Path
from unstructured.partition.auto import partition

def parse_document(file_path, output_base_path, output_filename=None):
    os.makedirs(output_base_path, exist_ok=True)

    if output_filename is None:
        base_name = os.path.basename(file_path)
        name_no_ext = os.path.splitext(base_name)[0]
        output_filename = f"{name_no_ext}.txt"

    full_output_path = os.path.join(output_base_path, output_filename)

    try:
        print(f"Parsing '{file_path}'...")

        elements = partition(filename=file_path)

        # print(f"Elements found in {file_path}: {elements}")

        filtered_elements = [
            el for el in elements 
            if el.category != "PageNumber"
        ]

        print(f"Original elements: {len(elements)}")
        print(f"After removing page numbers: {len(filtered_elements)}")
        print(f"Saving to '{full_output_path}'...")
        
        with open(full_output_path, "w", encoding="utf-8") as f:
            for element in filtered_elements:
                f.write(f"{str(element)}\n\n")
        
        print("Done.\n")

    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")


def iter_directory(dir_path, output_base):
    p = Path(dir_path)
    if not p.is_dir():
        print(f"Error: {dir_path} is not a valid directory.")
        return

    for file_path in p.iterdir():
        if file_path.is_file():
            parse_document(str(file_path), output_base)


if __name__ == "__main__":
    input_file_path = r"D:\prayas\DocCompare\data"
    output_dir = r"D:\prayas\DocCompare\python\output"
    
    # parse_document(input_file_path, output_base_path=output_dir)
    iter_directory(input_file_path, output_dir)

