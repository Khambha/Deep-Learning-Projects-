import streamlit as st
import cv2
import pytesseract
import re
from datetime import datetime
import tempfile


st.set_page_config(
    page_title="Card Expiry Detector",
    layout="centered"
)

st.title(":orange[Card Expiry Detector]")

pytesseract.pytesseract.tesseract_cmd=r"C:\Users\kevin\AppData\Local\Tesseract-OCR\tesseract.exe"

def preprocess_image(image_path):

    image = cv2.imread(image_path)
    image = cv2.resize(image, None, fx=2, fy=2)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    gray = cv2.GaussianBlur(gray, (5, 5), 0)
    processed = cv2.threshold(gray,0,255,cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]
    return processed




def extract_text(processed_image):

    config = r'--oem 3 --psm 6' #helps to make it completly into dark outlines

    text = pytesseract.image_to_string(processed_image,config=config)
    return text


def extract_expiry(text):

    pattern = r"\b(0[1-9]|1[0-2])\/([0-9]{2})\b" # to find pattern in range 00/00 - 12/99
    text = text.replace('O', '0') # to convert any O's to 0's
    match = re.search(pattern, text)

    if match:
        month = int(match.group(1))
        year = int(match.group(2))
        return month, year
    return None


def is_expired(expiry_month, expiry_year):

    current_date = datetime.now()
    current_month = current_date.month
    current_year = current_date.year % 100
    if expiry_year > current_year:
        return False

    elif expiry_year == current_year:
        if expiry_month >= current_month:
            return False
        return True
    return True

uploaded_file = st.file_uploader(
    "Upload Card Image",
    type=["png", "jpg", "jpeg"]
)

if uploaded_file is not None:

    st.image(
        uploaded_file,
        caption="Uploaded Card Image",
        use_container_width=True
    )

    # Save temp file
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(uploaded_file.read())
        temp_path = temp_file.name

    processed_image = preprocess_image(temp_path)
    st.image(processed_image)
    extracted_text = extract_text(processed_image)
    st.subheader("OCR Extracted Text")
    st.code(extracted_text)
    expiry = extract_expiry(extracted_text)
    if expiry is not None:
        month, year = expiry
        st.subheader("Detected Expiry Date")
        st.success(f"{month:02d}/{year}")
  
        expired = is_expired(month, year)
        st.subheader("Card Status")
        if expired:
            st.error("Card is EXPIRED")
        else:
            st.success("Card is VALID")
    else:
        st.error("Could not detect expiry date")