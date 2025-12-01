import os
from utils import extract_text_from_file, find_value

def test_extraction():
    pdf_path = r"D:\Code\compute\宇隆成本.pdf"
    if not os.path.exists(pdf_path):
        print(f"File not found: {pdf_path}")
        return

    print(f"Reading {pdf_path}...")
    with open(pdf_path, "rb") as f:
        content = f.read()
    
    text = extract_text_from_file(content, "宇隆成本.pdf")
    with open("debug_text.txt", "w", encoding="utf-8") as f:
        f.write(text)
    
    print("Text saved to debug_text.txt")

    val1 = find_value(text, "總累計值")
    print(f"總累計值 (Expected: 583,707,597): {val1}")

    val2 = find_value(text, "各項攤提")
    print(f"各項攤提 (Expected: 3,868,699): {val2}")

if __name__ == "__main__":
    test_extraction()
