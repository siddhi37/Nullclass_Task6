# Task 6: Nationality Detection
# Description: Predict nationality, emotion, additional features.

import cv2
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

class NationalityDetector:
    def __init__(self):
        # Placeholder models
        pass

    def detect(self, image_path):
        # Mock detections
        nationality = "Indian"
        emotion = "happy"
        age = 30
        dress_color = "blue"

        if nationality == "Indian":
            result = f"Nationality: {nationality}, Emotion: {emotion}, Age: {age}, Dress Color: {dress_color}"
        elif nationality == "United States":
            result = f"Nationality: {nationality}, Emotion: {emotion}, Age: {age}"
        elif nationality == "African":
            result = f"Nationality: {nationality}, Emotion: {emotion}, Dress Color: {dress_color}"
        else:
            result = f"Nationality: {nationality}, Emotion: {emotion}"

        return result

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Nationality Detector")
        self.detector = NationalityDetector()

        self.btn_load = tk.Button(root, text="Load Image", command=self.load_image)
        self.btn_load.pack()

        self.label_img = tk.Label(root)
        self.label_img.pack()

        self.btn_detect = tk.Button(root, text="Detect", command=self.detect)
        self.btn_detect.pack()

        self.label_result = tk.Label(root, text="", wraplength=400)
        self.label_result.pack()

        self.image_path = None

    def load_image(self):
        self.image_path = filedialog.askopenfilename(filetypes=[("Image files", "*.jpg *.png")])
        if self.image_path:
            img = Image.open(self.image_path)
            img = img.resize((300, 300))
            self.photo = ImageTk.PhotoImage(img)
            self.label_img.config(image=self.photo)

    def detect(self):
        if self.image_path:
            result = self.detector.detect(self.image_path)
            self.label_result.config(text=result)
        else:
            messagebox.showerror("Error", "Please load an image first")

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()