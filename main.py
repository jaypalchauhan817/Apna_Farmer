import os
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
import pyaudio
import wave
import time
import datetime
import sys
from faster_whisper import WhisperModel
from gtts import gTTS
import keyboard
from google_trans_new import google_translator

load_dotenv()

# Put your Hugging Face token here or in .env file as HF_TOKEN
HF_TOKEN = os.getenv("HF_TOKEN") or "YOUR_HUGGINGFACE_TOKEN"

# Set HF_TOKEN in environment for huggingface_hub
os.environ["HF_TOKEN"] = HF_TOKEN

# Force CPU usage to avoid CUDA compatibility issues
import os
os.environ["CUDA_VISIBLE_DEVICES"] = ""

model_name = "facebook/opt-1.3b"

print("Loading tokenizer...")
tokenizer = AutoTokenizer.from_pretrained(model_name, token=HF_TOKEN)

print("Loading model (CPU)...")
model = AutoModelForCausalLM.from_pretrained(
    model_name,
    device_map={"": "cpu"},   # force CPU to avoid CUDA crash
    torch_dtype=torch.float32,
    token=HF_TOKEN
)

print("Model loaded successfully!")

# Load Whisper model
print("Loading Whisper model...")
whisper_model = WhisperModel("small")

print("Whisper loaded successfully!")

# Initialize translator
translator = google_translator()

# Load the vector database
DB_PATH = "db"
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
    model_kwargs={"device": "cpu"}  # Force CPU for embeddings
)
db = FAISS.load_local(DB_PATH, embeddings, allow_dangerous_deserialization=True)

# Language support for Indian languages
LANGUAGE_CODES = {
    'en': 'English',
    'hi': 'Hindi',
    'ta': 'Tamil',
    'te': 'Telugu',
    'kn': 'Kannada',
    'ml': 'Malayalam',
    'bn': 'Bengali',
    'mr': 'Marathi',
    'pa': 'Punjabi',
    'gu': 'Gujarati',
}

selected_language = 'en'  # Default language

def select_language():
    """Allow user to select output language."""
    global selected_language
    print("\n" + "="*50)
    print("Select Output Language:")
    print("="*50)
    for code, name in LANGUAGE_CODES.items():
        print(f"  {code}: {name}")
    print("="*50)
    
    choice = input("Enter language code (default: en): ").strip().lower()
    if choice in LANGUAGE_CODES:
        selected_language = choice
        print(f"✓ Language set to: {LANGUAGE_CODES[selected_language]}\n")
    else:
        print(f"✓ Using default language: {LANGUAGE_CODES[selected_language]}\n")

def record_audio(filename="temp_audio.wav"):
    """Record audio while SPACEBAR is held down."""
    print("Press and hold SPACEBAR to start recording. Release to stop.")
    
    # Wait for space press
    while not keyboard.is_pressed('space'):
        time.sleep(0.01)
    
    print("Recording... Speak now!")
    chunk = 1024
    format = pyaudio.paInt16
    channels = 1
    rate = 44100

    p = pyaudio.PyAudio()
    stream = p.open(format=format,
                    channels=channels,
                    rate=rate,
                    input=True,
                    frames_per_buffer=chunk)

    frames = []

    while keyboard.is_pressed('space'):
        data = stream.read(chunk)
        frames.append(data)

    print("Recording stopped.")
    stream.stop_stream()
    stream.close()
    p.terminate()

    wf = wave.open(filename, 'wb')
    wf.setnchannels(channels)
    wf.setsampwidth(p.get_sample_size(format))
    wf.setframerate(rate)
    wf.writeframes(b''.join(frames))
    wf.close()

def transcribe_audio(filename):
    """Transcribe audio using faster-whisper."""
    segments, info = whisper_model.transcribe(filename)
    text = " ".join([seg.text for seg in segments])
    lang = info.language
    return text, lang

def speak_text(text, language):
    """Convert text to speech using Google TTS (supports Indian languages)."""
    try:
        # Use Google TTS for Indian language support
        tts = gTTS(text=text, lang=language, slow=False)
        
        # Save to temporary audio file
        temp_audio_file = f"temp_tts_{language}.mp3"
        tts.save(temp_audio_file)
        
        # Play audio using system default player
        os.system(f'start {temp_audio_file}')
        
        # Wait a bit for audio to start playing
        time.sleep(1)
        
        # Clean up after a delay
        time.sleep(len(text.split()) * 0.5)  # Rough estimate
        if os.path.exists(temp_audio_file):
            os.remove(temp_audio_file)
            
    except Exception as e:
        print(f"Text-to-speech failed: {e}")
        print("Continuing without voice output...")

def generate_response(query):
    # Retrieve relevant documents
    docs = db.similarity_search(query, k=3)
    context = "\n".join([doc.page_content for doc in docs])
    
    # Get current date and time
    current_datetime = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Create prompt with context and current time
    prompt = f"Current date and time: {current_datetime}\n\nContext: {context}\n\nQuestion: {query}\n\nAnswer:"
    
    inputs = tokenizer(prompt, return_tensors="pt")
    outputs = model.generate(
        **inputs, 
        max_new_tokens=200, 
        do_sample=True, 
        temperature=0.7, 
        top_p=0.9,
        repetition_penalty=1.1,
        pad_token_id=tokenizer.eos_token_id
    )
    
    full_output = tokenizer.decode(outputs[0], skip_special_tokens=True)
    # Extract only the answer part
    answer = full_output.split("Answer:")[-1].strip()
    return answer

# Test
print("Welcome to Agri-Llama! Ask me any agriculture-related questions.")
print("Voice-enabled with multilingual support (Indian Languages)\n")

# Select language at startup
select_language()

while True:
    mode = input("Choose input mode (text/voice/lang/quit): ").lower().strip()
    
    if mode in ['quit', 'exit', 'q']:
        print("Goodbye!")
        break
    
    if mode == 'lang':
        select_language()
        continue
    
    detected_lang = selected_language  # Default for text mode
    
    if mode == 'voice':
        record_audio()
        query, detected_lang = transcribe_audio("temp_audio.wav")
        print(f"You said: {query} (Language: {detected_lang})")
    elif mode == 'text':
        query = input("Your question: ")
        if query.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break
    else:
        query = input("Your question: ")
        if query.lower() in ['quit', 'exit', 'q']:
            print("Goodbye!")
            break
    
    # Translate query to English for RAG
    try:
        if detected_lang != "en":
            en_query = translator.translate(query, lang_src='auto', lang_tgt='en')[0]
        else:
            en_query = query
    except Exception as e:
        print(f"Translation failed: {e}. Using original text.")
        en_query = query
    
    # Get response in English
    response_en = generate_response(en_query)
    
    # Translate response back to detected language
    try:
        if detected_lang != "en":
            final_response = translator.translate(response_en, lang_src='en', lang_tgt=detected_lang)[0]
        else:
            final_response = response_en
    except Exception as e:
        print(f"Translation failed: {e}. Using English response.")
        final_response = response_en
    
    print(f"AI: {final_response}")
    
    # Voice output with detected or selected language
    lang_name = LANGUAGE_CODES.get(detected_lang, detected_lang)
    speak_choice = input(f"Speak the answer in {lang_name}? (y/n): ").lower().strip()
    if speak_choice == 'y':
        speak_text(final_response, language=detected_lang)
    
    print("-" * 50)

