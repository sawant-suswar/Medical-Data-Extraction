from pdf2image import convert_from_path
import util
import pytesseract
from prescription_parser import Prescription_Parser
from patient_details_parser import Patient_Details_Parser

POPPLER_PATH = "C:\\poppler-26.09.0\\Library\\bin"
pytesseract.pytesseract.tesseract_cmd = 'C:\\Program Files\\Tesseract-OCR\\tesseract.exe'

def extractor(file_path,file_format):
    pages = convert_from_path(file_path,poppler_path=POPPLER_PATH)
    img = util.pre_process_image(pages[0])
    text = pytesseract.image_to_string(img, lang='eng')
    if file_format == "prescription":
        extracted_data = Prescription_Parser(text).parse()
    elif file_format == "patient_details":
        extracted_data = Patient_Details_Parser(text).parse()
    else:
        raise Exception(f"Invalid File Format {file_format}")
    return extracted_data


if __name__=='__main__':
    data = extractor("../resources/prescription/pre_2.pdf","prescription")
    print(data)