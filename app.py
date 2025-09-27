import streamlit as st
import io
import base64
from PIL import Image
import pandas as pd
from ocr_utils import extract_telugu_text
from tts_utils import convert_to_speech
from dataset_utils import find_text_in_dataset, load_dataset

def main():
    st.set_page_config(
        page_title="Telugu OCR-to-Speech System",
        page_icon="🗣️",
        layout="wide"
    )
    
    st.title("🗣️ Telugu OCR-to-Speech System")
    st.markdown("### Extract Telugu text from images, convert to speech, and search in book previews")
    
    # Initialize session state
    if 'extracted_text' not in st.session_state:
        st.session_state.extracted_text = ""
    if 'audio_data' not in st.session_state:
        st.session_state.audio_data = None
    if 'match_results' not in st.session_state:
        st.session_state.match_results = None
    
    # Load dataset
    try:
        dataset = load_dataset()
        st.success(f"✅ Loaded {len(dataset)} book previews in dataset")
    except Exception as e:
        st.error(f"❌ Error loading dataset: {str(e)}")
        dataset = pd.DataFrame()
    
    # File upload section
    st.subheader("📤 Upload Image")
    uploaded_file = st.file_uploader(
        "Choose an image file containing Telugu text",
        type=['png', 'jpg', 'jpeg'],
        help="Supported formats: PNG, JPG, JPEG"
    )
    
    if uploaded_file is not None:
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.subheader("📷 Uploaded Image")
            image = Image.open(uploaded_file)
            st.image(image, caption="Uploaded Image", use_column_width=True)
            
            # OCR Processing
            if st.button("🔍 Extract Telugu Text", type="primary"):
                with st.spinner("Extracting Telugu text from image..."):
                    try:
                        extracted_text = extract_telugu_text(image)
                        if extracted_text.strip():
                            st.session_state.extracted_text = extracted_text
                            st.success("✅ Text extraction completed!")
                        else:
                            st.warning("⚠️ No Telugu text found in the image")
                    except Exception as e:
                        st.error(f"❌ OCR Error: {str(e)}")
        
        with col2:
            st.subheader("📝 Extracted Text")
            if st.session_state.extracted_text:
                st.text_area(
                    "Telugu Text:",
                    value=st.session_state.extracted_text,
                    height=200,
                    help="Extracted Telugu text from the image"
                )
                
                # TTS Conversion
                col2_1, col2_2 = st.columns([1, 1])
                
                with col2_1:
                    if st.button("🎵 Convert to Speech", type="secondary"):
                        with st.spinner("Converting text to Telugu speech..."):
                            try:
                                audio_data = convert_to_speech(st.session_state.extracted_text)
                                if audio_data:
                                    st.session_state.audio_data = audio_data
                                    st.success("✅ Speech conversion completed!")
                                else:
                                    st.error("❌ Failed to convert text to speech")
                            except Exception as e:
                                st.error(f"❌ TTS Error: {str(e)}")
                
                with col2_2:
                    if st.button("🔍 Search in Dataset", type="secondary"):
                        with st.spinner("Searching in Telugu book previews..."):
                            try:
                                matches = find_text_in_dataset(st.session_state.extracted_text, dataset)
                                st.session_state.match_results = matches
                                if matches:
                                    st.success(f"✅ Found {len(matches)} matches!")
                                else:
                                    st.info("ℹ️ No matches found in dataset")
                            except Exception as e:
                                st.error(f"❌ Search Error: {str(e)}")
            else:
                st.info("👆 Upload an image and extract text to see results here")
    
    # Audio playback section
    if st.session_state.audio_data:
        st.subheader("🎵 Telugu Speech Output")
        audio_base64 = base64.b64encode(st.session_state.audio_data).decode()
        audio_html = f"""
        <audio controls autoplay>
            <source src="data:audio/mp3;base64,{audio_base64}" type="audio/mpeg">
            Your browser does not support the audio element.
        </audio>
        """
        st.markdown(audio_html, unsafe_allow_html=True)
        
        # Download button for audio
        st.download_button(
            label="💾 Download Audio",
            data=st.session_state.audio_data,
            file_name="telugu_speech.mp3",
            mime="audio/mpeg"
        )
    
    # Search results section
    if st.session_state.match_results is not None:
        st.subheader("📚 Dataset Search Results")
        
        if st.session_state.match_results:
            for i, match in enumerate(st.session_state.match_results, 1):
                with st.expander(f"📖 Match {i}: {match['title']}", expanded=True):
                    col1, col2 = st.columns([2, 1])
                    
                    with col1:
                        st.write(f"**Book Title:** {match['title']}")
                        st.write(f"**Author:** {match['author']}")
                        st.write(f"**Match Confidence:** {match['confidence']:.2%}")
                        st.write(f"**Preview Text:** {match['preview_text'][:200]}...")
                    
                    with col2:
                        st.write(f"**Publication Year:** {match['year']}")
                        st.write(f"**Genre:** {match['genre']}")
                        st.write(f"**Pages:** {match['pages']}")
                        
                        if match.get('pdf_path'):
                            st.write(f"**PDF Available:** ✅")
                            # Note: In a real implementation, you would provide actual PDF download
                            st.button(f"📄 View PDF", key=f"pdf_{i}", help="PDF viewing functionality")
                        else:
                            st.write(f"**PDF Available:** ❌")
        else:
            st.info("🔍 No matches found in the Telugu book preview dataset")
            st.write("The extracted text does not match any content in our current database.")
    
    # Information section
    with st.expander("ℹ️ About this System"):
        st.markdown("""
        ### How it works:
        1. **Upload Image**: Upload a scanned image containing Telugu text
        2. **OCR Processing**: Tesseract extracts Unicode Telugu text from the image
        3. **Text-to-Speech**: gTTS converts the extracted text to Telugu audio
        4. **Dataset Search**: The system searches for matching content in Telugu book previews
        5. **Results**: View matches with confidence scores and metadata
        
        ### Supported Features:
        - ✅ Multiple image formats (PNG, JPG, JPEG)
        - ✅ Telugu OCR with Tesseract
        - ✅ Telugu speech synthesis
        - ✅ Audio playback and download
        - ✅ Text matching with confidence scores
        - ✅ Book metadata display
        
        ### Technical Stack:
        - **OCR**: Tesseract with Telugu language pack
        - **TTS**: Google Text-to-Speech (gTTS)
        - **Interface**: Streamlit
        - **Image Processing**: Pillow (PIL)
        """)

if __name__ == "__main__":
    main()
