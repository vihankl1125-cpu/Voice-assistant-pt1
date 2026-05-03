import speech_recognition as sr
import pyttsx3
import asyncio
from googletrans import Translator
def speak(text,language="en"):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
    voices = engine.getProperty('voices')
    if language == "en":
        engine.setProperty('voice',voices[0].id)
    else:
        engine.setProperty('voice',voices[1].id)
    engine.say(text)
    engine.runAndWait()
def speech_to_text():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Please speak now in English....")
        audio = recognizer.listen(source)
    try:
        print("Recognizing...")
        text = recognizer.recognize_google(audio, language ="en-US")
        print(f"You said: {text}")
        return text
    except sr.UnknownValueError:
        print("Sorry, I could not understand the audio.")
    except sr.RequestError as e:
        print(f"API Error: {e}")
        return ""
async def translate_text(text, target_language ="es"):
    translator = Translator()
    translation = await translator.translate(text, dest=target_language)
    print(f"Translated Text: {translation.text}")
    return translation.text
def display_language_option():
    print("Select the language you want to translate to:")
    print("1.Hindi(hi)")
    print("2.Tamil(ta)")
    print("3.Telugu(te)")
    print("4.Kannada(kn)")
    print("5.Malayalam(ml)")
    print("6.Gujarati(gu)")
    print("7.Bengali(bn)")
    print("8.Punjabi(pa)")
    print("9.Marathi(mr)")
    print("10.Odia(od)")
    choice = input("Enter the number corresponding to your choice(1-10): ")
    language_dict={
        "1": "hi",
        "2": "ta",
        "3": "te",
        "4": "kn",
        "5": "ml",
        "6": "gu",
        "7": "bn",
        "8": "pa",
        "9": "mr",
        "10": "od"}
    return language_dict.get(choice, "es")
async def main():
    target_language = display_language_option()
    original_text = speech_to_text()
    if original_text:
        translated_text = await translate_text(original_text, target_language=target_language)
        speak(translated_text, language="en")
        print("Translation complete.")
if __name__ == "__main__":
    asyncio.run(main())



    

