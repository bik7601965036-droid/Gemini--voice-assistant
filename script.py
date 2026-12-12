from gtts import gTTS
from google import genai
client = genai.Client(api_key= 
import speech_recognition as sr
text = "नमसते"
tts = gTTS(text=text, lang='hi')
tts.save('output.mp3')
r = sr.Recognizer()
mic = sr.Microphone()
with mic as source:
    audio = r.listen(source,timeout=5)
    print('sun raha hoon')
    print (r.recognize_google(audio))
    user_text = r.recognize_google(audio)
    response = client.models.generate_content(model='gemini-3.5-flash',contents=user_text)
    print(response.text)
