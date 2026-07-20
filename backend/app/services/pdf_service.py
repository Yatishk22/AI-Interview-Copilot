import os
import fitz

def save_uploaded_file(file):

    upload_folder = "uploads"

    os.makedirs(upload_folder, exist_ok=True)

    file_path = os.path.join(upload_folder, file.filename)

    with open(file_path, "wb") as resume:
        resume.write(file.file.read())

    return file_path

def extract_text_from_pdf(file_path):

    pdf = fitz.open(file_path)

    text = ""

    for page in pdf:

        text += page.get_text()

    pdf.close()

    return text