import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

import customtkinter as ctk
from tkinter import filedialog
from PIL import Image
import pytesseract
from googletrans import Translator
from gtts import gTTS
import os
import pygame
pygame.mixer.init()
translator = Translator()

languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "Kannada": "kn"
}

ctk.set_appearance_mode("dark")

root = ctk.CTk()
root.geometry("900x700")
root.title("Document Reader For Illiterate Users")

selected_text = ""

def upload_image():
    global selected_text

    file_path = filedialog.askopenfilename(
        filetypes=[
            ("Images", "*.png *.jpg *.jpeg")
        ]
    )

    if not file_path:
        return

    img = Image.open(file_path)

    extracted_text = pytesseract.image_to_string(img)

    selected_text = extracted_text

    original_box.delete("1.0", "end")
    original_box.insert("end", extracted_text)


def translate_text():
    global selected_text

    if not selected_text:
        return

    lang = languages[lang_var.get()]

    translated = translator.translate(
        selected_text,
        dest=lang
    )

    translated_box.delete("1.0", "end")
    translated_box.insert("end", translated.text)


def speak_text():
    text = translated_box.get("1.0", "end").strip()

    if not text:
        return

    lang = languages[lang_var.get()]

    tts = gTTS(text=text, lang=lang)

   

    tts.save("speech.mp3")

    pygame.mixer.music.load("speech.mp3")
    pygame.mixer.music.play()

title = ctk.CTkLabel(
    root,
    text="Document Reader For Illiterate Users",
    font=("Arial", 28, "bold")
)
title.pack(pady=20)

frame = ctk.CTkFrame(root)
frame.pack(fill="x", padx=20)

lang_var = ctk.StringVar(value="Telugu")

menu = ctk.CTkOptionMenu(
    frame,
    values=list(languages.keys()),
    variable=lang_var
)
menu.pack(side="left", padx=10, pady=10)

upload_btn = ctk.CTkButton(
    frame,
    text="Upload Image",
    command=upload_image
)
upload_btn.pack(side="left", padx=10)

translate_btn = ctk.CTkButton(
    frame,
    text="Translate",
    command=translate_text
)
translate_btn.pack(side="left", padx=10)

speak_btn = ctk.CTkButton(
    frame,
    text="Read Aloud",
    command=speak_text
)
speak_btn.pack(side="left", padx=10)

ctk.CTkLabel(root, text="Extracted Text").pack()

original_box = ctk.CTkTextbox(root, height=200)
original_box.pack(fill="x", padx=20)

ctk.CTkLabel(root, text="Translated Text").pack()

translated_box = ctk.CTkTextbox(root, height=200)
translated_box.pack(fill="x", padx=20)
root.mainloop()