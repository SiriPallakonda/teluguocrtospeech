import pytesseract
from PIL import Image
import cv2
import numpy as np

def preprocess_image(image):
    """
    Preprocess the image for better OCR results
    """
    # Convert PIL image to numpy array
    img_array = np.array(image)
    
    # Convert to grayscale if it's colored
    if len(img_array.shape) == 3:
        gray = cv2.cvtColor(img_array, cv2.COLOR_RGB2GRAY)
    else:
        gray = img_array
    
    # Apply denoising
    denoised = cv2.fastNlMeansDenoising(gray)
    
    # Apply thresholding to get binary image
    _, thresh = cv2.threshold(denoised, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    
    # Morphological operations to clean up the image
    kernel = np.ones((1, 1), np.uint8)
    cleaned = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel)
    
    return cleaned

def extract_telugu_text(image):
    """
    Extract Telugu text from image using Tesseract OCR
    """
    try:
        # Preprocess the image
        processed_image = preprocess_image(image)
        
        # Configure Tesseract for Telugu
        # Language code for Telugu is 'tel'
        custom_config = r'--oem 3 --psm 6 -l tel'
        
        # Extract text
        text = pytesseract.image_to_string(processed_image, config=custom_config)
        
        # Clean up the extracted text
        cleaned_text = text.strip()
        
        # Remove extra whitespaces and newlines
        cleaned_text = ' '.join(cleaned_text.split())
        
        return cleaned_text
        
    except Exception as e:
        raise Exception(f"OCR processing failed: {str(e)}")

def get_text_confidence(image):
    """
    Get confidence scores for the extracted text
    """
    try:
        processed_image = preprocess_image(image)
        custom_config = r'--oem 3 --psm 6 -l tel'
        
        # Get detailed information including confidence
        data = pytesseract.image_to_data(processed_image, config=custom_config, output_type=pytesseract.Output.DICT)
        
        # Calculate average confidence for words with confidence > 0
        confidences = [int(conf) for conf in data['conf'] if int(conf) > 0]
        
        if confidences:
            avg_confidence = sum(confidences) / len(confidences)
            return avg_confidence
        else:
            return 0
            
    except Exception as e:
        return 0
