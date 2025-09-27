from gtts import gTTS
import io
import tempfile
import os

def convert_to_speech(text, language='te'):
    """
    Convert Telugu text to speech using gTTS
    """
    try:
        if not text or not text.strip():
            raise ValueError("Text is empty or None")
        
        # Create gTTS object for Telugu
        tts = gTTS(text=text, lang=language, slow=False)
        
        # Create a BytesIO buffer to store audio data
        audio_buffer = io.BytesIO()
        
        # Save audio to buffer
        tts.write_to_fp(audio_buffer)
        audio_buffer.seek(0)
        
        # Return audio data as bytes
        return audio_buffer.getvalue()
        
    except Exception as e:
        raise Exception(f"Text-to-speech conversion failed: {str(e)}")

def save_audio_file(audio_data, filename="telugu_speech.mp3"):
    """
    Save audio data to a file
    """
    try:
        with open(filename, 'wb') as f:
            f.write(audio_data)
        return filename
    except Exception as e:
        raise Exception(f"Failed to save audio file: {str(e)}")

def validate_telugu_text(text):
    """
    Basic validation to check if text contains Telugu characters
    """
    # Telugu Unicode range: 0C00-0C7F
    telugu_range = range(0x0C00, 0x0C80)
    
    for char in text:
        if ord(char) in telugu_range:
            return True
    
    return False

def get_supported_languages():
    """
    Get list of supported languages for gTTS
    """
    try:
        from gtts.lang import tts_langs
        return tts_langs()
    except:
        return {'te': 'Telugu', 'en': 'English', 'hi': 'Hindi'}
