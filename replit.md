# Telugu OCR-to-Speech System

## Overview

This is a Streamlit-based web application that processes Telugu text from images using Optical Character Recognition (OCR), converts the extracted text to speech, and searches for matching content in a dataset of Telugu book previews. The system combines computer vision, natural language processing, and text-to-speech synthesis to create an accessible tool for Telugu language content.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Streamlit Web Interface**: Single-page application built with Streamlit for user interaction
- **Multi-column Layout**: Wide layout with responsive columns for image display and results
- **Session State Management**: Maintains extracted text, audio data, and search results across user interactions
- **File Upload Component**: Supports PNG, JPG, and JPEG image formats for OCR processing

### Backend Architecture
- **Modular Design**: Separated into distinct utility modules for different functionalities
- **OCR Processing Pipeline**: 
  - Image preprocessing using OpenCV for noise reduction and enhancement
  - Tesseract OCR with Telugu language support (`tel` language code)
  - Text cleaning and normalization
- **Text-to-Speech Engine**: Google Text-to-Speech (gTTS) integration for Telugu audio generation
- **Search System**: Fuzzy string matching using difflib for content discovery in book dataset

### Data Processing Components
- **Dataset Parser**: Extracts metadata from Telugu book filenames with structured naming conventions
- **Text Matching Algorithm**: Implements similarity-based search with configurable thresholds
- **Image Preprocessing**: OpenCV-based enhancement including denoising, thresholding, and morphological operations

### File Structure and Data Flow
- `app.py`: Main Streamlit application orchestrating the entire workflow
- `ocr_utils.py`: Handles image preprocessing and Telugu text extraction
- `tts_utils.py`: Manages text-to-speech conversion and audio file operations
- `dataset_utils.py`: Provides dataset loading, search functionality, and text matching
- `dataset_parser.py`: Parses Telugu book metadata from standardized filename patterns

### Error Handling and Validation
- **Input Validation**: Checks for valid image formats and non-empty text
- **Telugu Text Validation**: Unicode range validation for Telugu characters (0x0C00-0x0C80)
- **Graceful Degradation**: Fallback mechanisms for missing dataset files or processing failures

## External Dependencies

### Core Libraries
- **Streamlit**: Web application framework for the user interface
- **PIL (Pillow)**: Image processing and manipulation
- **OpenCV (cv2)**: Advanced image preprocessing and computer vision operations
- **NumPy**: Numerical operations for image array processing

### OCR and Language Processing
- **Pytesseract**: Python wrapper for Tesseract OCR engine with Telugu language support
- **Tesseract OCR Engine**: Requires Telugu language data files for accurate text recognition

### Text-to-Speech
- **gTTS (Google Text-to-Speech)**: Cloud-based speech synthesis for Telugu language
- **Internet Connection**: Required for gTTS API calls

### Data Management
- **Pandas**: Dataset manipulation and CSV file operations for book metadata
- **difflib**: Built-in Python library for fuzzy string matching and similarity calculations

### File System Dependencies
- **CSV Dataset**: `telugu_books_dataset.csv` containing parsed book metadata
- **Book Preview Files**: PDF files with standardized naming convention in dataset directory
- **Temporary Audio Files**: Generated MP3 files for speech output

### System Requirements
- **Telugu Font Support**: System fonts capable of rendering Telugu Unicode characters
- **Audio Playback**: Browser or system audio capabilities for speech output
- **File I/O Permissions**: Read/write access for dataset files and temporary audio generation