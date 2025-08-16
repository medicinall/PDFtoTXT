import PyPDF2
import sys
import re
import os

def pdf_to_txt(pdf_path, txt_path):
    # Open The PDF
    with open(pdf_path, 'rb') as pdf_file:
        reader = PyPDF2.PdfReader(pdf_file)
        
        full_text = ""
        for page_num, page in enumerate(reader.pages):
            text = page.extract_text()
            if text:
                
                cleaned_text = '\n'.join(re.sub(r'[ \t]+', ' ', line).strip() for line in text.splitlines())
                full_text += cleaned_text + "\n\n"  

    # Save on a txt file 
    with open(txt_path, 'w', encoding='utf-8') as txt_file:
        txt_file.write(full_text.strip())

    print(f"transcription completed : {txt_path}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage : python pdftotxt.py fichier.pdf [output.txt]")
        sys.exit(1)
    
    pdf_input = sys.argv[1]
    txt_output = sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(pdf_input)[0] + ".txt"

    pdf_to_txt(pdf_input, txt_output)
