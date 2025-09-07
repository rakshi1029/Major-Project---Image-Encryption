import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import numpy as np
import os
import cv2
import time

root = tk.Tk()
root.title("Image Encryption & Decryption App")
root.geometry("1100x700")  # Make window large enough for buttons

# ---------- Global Variables ----------
original_image = None
encrypted_image = None
cipher_image = None
decrypted_image = None

# ---------- Background Image ----------
def load_background():
    bg_file = filedialog.askopenfilename(
        title="Select Background Image",
        filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
    )
    if bg_file:
        bg_image = Image.open(bg_file)
        bg_image = bg_image.resize((1100, 700))
        bg_img = ImageTk.PhotoImage(bg_image)
        bg_label = tk.Label(root, image=bg_img)
        bg_label.image = bg_img  # Keep reference
        bg_label.place(x=0, y=0, relwidth=1, relheight=1)
    else:
        bg_label = tk.Label(root, bg="lightgrey")
        bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# ---------- Image Display ----------
label = tk.Label(root)
label.place(x=50, y=130)

image_status_label = tk.Label(root, font=("Helvetica", 16, "italic"))
image_status_label.place(x=50, y=100)

# ---------- Browse Image ----------
def browse_image():
    global original_image
    file_path = filedialog.askopenfilename(
        title="Select Image",
        filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
    )
    if file_path:
        original_image = Image.open(file_path)
        original_image = original_image.resize((512, 512))
        photo = ImageTk.PhotoImage(original_image)
        label.config(image=photo)
        label.image = photo
        image_status_label.config(text="Original Image")

# ---------- Buttons ----------
title_label = tk.Label(root, text="IMAGE SECURITY USING SCAN PATTERN AND CHAOTIC MAP",
                       font=("Helvetica", 18, "bold"), fg="magenta")
title_label.pack(pady=10)

browse_button = tk.Button(root, text="Browse Image", command=browse_image, width=20, height=2)
browse_button.place(x=800, y=50)

bg_button = tk.Button(root, text="Select Background", command=load_background, width=20, height=2)
bg_button.place(x=800, y=120)

root.mainloop()
