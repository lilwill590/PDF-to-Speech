import pyttsx3
import PyPDF2

file = open("New Resume.pdf","rb")
pdf_reader = PyPDF2.PdfReader(file)
total_pages = len(pdf_reader.pages)

# Adjust page number depending on file
for page_number in range(1, total_pages):
    page = pdf_reader.pages[page_number]
    text = page.extract_text()

    speech = pyttsx3.init()
    speech.say(text)
    speech.runAndWait()
