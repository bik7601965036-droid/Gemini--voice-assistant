from google.genai import types
import io
import os
import pygame
from gtts import gTTS
from google import genai
client = genai.Client(api_key=
history =[]
import speech_recognition as sr
text = "नमसते"
tts = gTTS(text=text, lang='hi')
tts.save('output.mp3')
r = sr.Recognizer()
mic = sr.Microphone()
while True:
    config = types.GenerateContentConfig(system_instruction= 'You are clam and supportive AI assistant')
    with mic as source:
                audio = r.listen(source,timeout=3, phrase_time_limit=10)
                print('sun raha hoon')
                print (r.recognize_google(audio))
                try:
                        user_text = r.recognize_google(audio)
                except sr.UnknownValueError:
                        continue
                history.append(user_text)
                response = client.models.generate_content(model='gemini-3.5-flash',contents=history,config=config)
                history.append(response.text)
                print(response.text)
                tts_response = gTTS(text=response.text,lang='hi')
                fp = io.BytesIO()
                tts_response.write_to_fp(fp)
                fp.seek(0)
                pygame.mixer.init()
                pygame.mixer.music.load(fp)
                pygame.mixer.music.play()
    
              
