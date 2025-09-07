import tkinter as tk
from tkinter import filedialog, PhotoImage
from PIL import Image, ImageTk
import numpy as np
import os

# --- Main Window ---
root = tk.Tk()
root.title("CHAOTIC MAP BASED IMAGE ENCRYPTION WITH SCAN PATTERN TECHNIQUE")
root.geometry("1250x720")

# --- Global Variables ---
original_image = None
zeta_encrypted = None
arnold_encrypted = None
diffused_image = None
recovered_image = None
recovered_image_final = None
entered_key = None   # Key entered at encryption

# --- Background ---
bg_path = r"C:\Users\raksh\OneDrive\Desktop\Images\black image.jpg"

if os.path.exists(bg_path):
    bg_pil = Image.open(bg_path)
    bg_resized = bg_pil.resize((1400, 1200))
    bg_img = ImageTk.PhotoImage(bg_resized)
    bg_label = tk.Label(root, image=bg_img)
    bg_label.image = bg_img
else:
    bg_label = tk.Label(root, bg="black")

bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# --- Title ---
title_label = tk.Label(
    root,
    text="CHAOTIC MAP BASED IMAGE ENCRYPTION WITH SCAN PATTERN TECHNIQUE",
    font=("Helvetica", 18, "bold"),
    fg="white",
    bg="#2c3e53",
    padx=10,
    pady=10
)
title_label.pack(fill="x")

# --- Main Frames ---
main_frame = tk.Frame(root, bg="black")
main_frame.pack(fill="both", expand=True, padx=20, pady=10)

left_frame = tk.Frame(main_frame, bg="black", bd=2, relief="ridge")
left_frame.pack(side="left", fill="y", padx=10, pady=10)

center_frame = tk.Frame(main_frame, bg="black")
center_frame.pack(side="left", expand=True, fill="both", padx=10, pady=10)

bg_png_path = r"C:\Users\raksh\OneDrive\Desktop\Images\image2.jpg"
if os.path.exists(bg_png_path):
    bg_pil = Image.open(bg_png_path)

    def resize_bg(event):
        resized = bg_pil.resize((event.width, event.height))
        new_bg = ImageTk.PhotoImage(resized)
        bg_label_center.config(image=new_bg)
        bg_label_center.image = new_bg

    bg_label_center = tk.Label(center_frame, bg="black")
    bg_label_center.place(x=0, y=0, relwidth=1, relheight=1)
    center_frame.bind("<Configure>", resize_bg)
else:
    bg_label_center = tk.Label(center_frame, bg="black")
    bg_label_center.place(x=0, y=0, relwidth=1, relheight=1)

label = tk.Label(center_frame, bg="black")
label.pack(pady=20)

image_status_label = tk.Label(center_frame, font=("Helvetica", 14, "italic"), bg="black", fg="white")
image_status_label.pack(pady=10)

bg_label_center.lower()

right_frame = tk.Frame(main_frame, bg="black", bd=2, relief="ridge")
right_frame.pack(side="right", fill="y", padx=10, pady=10)

# ---------------- Custom Black Popup ----------------
def black_popup(title, message, color="white"):
    popup = tk.Toplevel(root)
    popup.title(title)
    popup.geometry("400x200")
    popup.configure(bg="black")

    tk.Label(popup, text=message,
             font=("Helvetica", 13, "bold"),
             bg="black", fg=color,
             wraplength=350, justify="center").pack(pady=40)

    tk.Button(popup, text="OK", command=popup.destroy,
              bg=color, fg="black", font=("Helvetica", 12, "bold"),
              width=10).pack(pady=20)

# ---------------- Utility Functions ----------------
def show_image(pil_image, status="Image"):
    photo = ImageTk.PhotoImage(pil_image)
    label.config(image=photo)
    label.image = photo
    image_status_label.config(text=status)

def browse_image():
    global original_image
    path = filedialog.askopenfilename(filetypes=[("Image Files", "*.png *.jpg *.jpeg")])
    if path:
        original_image = Image.open(path).resize((512, 512))
        show_image(original_image, "Original Image")

# --- Secret Key Popups (Black Theme) ---
def ask_key_for_encryption(callback):
    def submit_key():
        global entered_key
        user_key = key_entry.get()
        if user_key.strip() == "":
            black_popup("Error", "Key cannot be empty", "red")
            return
        entered_key = user_key
        key_window.destroy()
        callback()

    key_window = tk.Toplevel(root)
    key_window.title("Enter Secret Key")
    key_window.geometry("350x180")
    key_window.configure(bg="black")

    tk.Label(key_window, text="Enter Secret Key for Encryption:",
             font=("Helvetica", 12, "bold"), bg="black", fg="white").pack(pady=10)

    key_entry = tk.Entry(key_window, show="*", font=("Helvetica", 12), bg="white", fg="black")
    key_entry.pack(pady=5)

    tk.Button(key_window, text="Submit", command=submit_key,
              bg="green", fg="white", font=("Helvetica", 12, "bold")).pack(pady=10)

def ask_key_for_decryption(callback):
    def submit_key():
        user_key = key_entry.get()
        if user_key.strip() == "":
            black_popup("Error", "Key cannot be empty", "red")
            return
        if entered_key is None:
            black_popup("Error", "No encryption key was set earlier!", "red")
            return
        if user_key != entered_key:
            black_popup("Error", "Invalid Key! Cannot Decrypt", "red")
            key_window.destroy()
            return
        key_window.destroy()
        callback()

    key_window = tk.Toplevel(root)
    key_window.title("Enter Secret Key for Decryption")
    key_window.geometry("350x180")
    key_window.configure(bg="black")

    tk.Label(key_window, text="Enter Secret Key for Decryption:",
             font=("Helvetica", 12, "bold"), bg="black", fg="white").pack(pady=10)

    key_entry = tk.Entry(key_window, show="*", font=("Helvetica", 12), bg="white", fg="black")
    key_entry.pack(pady=5)

    tk.Button(key_window, text="Submit", command=submit_key,
              bg="red", fg="white", font=("Helvetica", 12, "bold")).pack(pady=10)

# ---------------- Encryption Functions ----------------
def zeta_z_operation():
    global original_image, zeta_encrypted
    if not original_image:
        black_popup("Warning", "Select an image first", "yellow")
        return

    width, height = original_image.size
    pixels = list(original_image.getdata())

    def zeta_z_scan(width, height):
        pattern = []
        for d in range(width + height - 1):
            if d % 2 == 0:
                for x in range(min(d, width - 1), max(0, d - height + 1) - 1, -1):
                    pattern.append((x, d - x))
            else:
                for y in range(min(d, height - 1), max(0, d - width + 1) - 1, -1):
                    pattern.append((d - y, y))
        return pattern

    scan_pattern = zeta_z_scan(width, height)
    rearranged_pixels = [pixels[y * width + x] for x, y in scan_pattern]

    zeta_encrypted = Image.new('RGB', (width, height))
    zeta_encrypted.putdata(rearranged_pixels)
    show_image(zeta_encrypted, "Zeta-Z Scan Encrypted")

def arnold_cat_map(image_array, iterations=50):
    h, w = image_array.shape[:2]
    arr = image_array.copy()
    for _ in range(iterations):
        tmp = arr.copy()
        for y in range(h):
            for x in range(w):
                new_x = (2 * x + y) % w
                new_y = (x + y) % h
                arr[new_y, new_x] = tmp[y, x]
    return arr

def arnold_cat_map_decrypt(arr, iterations=50):
    h, w = arr.shape[:2]
    tmp_arr = arr.copy()
    for _ in range(iterations):
        tmp = tmp_arr.copy()
        for y in range(h):
            for x in range(w):
                new_x = (x - y) % w
                new_y = (-x + 2 * y) % h
                tmp_arr[new_y, new_x] = tmp[y, x]
    return tmp_arr

def encrypt_arnold_cat():
    global zeta_encrypted, arnold_encrypted
    if zeta_encrypted is None:
        black_popup("Warning", "Perform Zeta-Z Scan first", "yellow")
        return
    arr = np.array(zeta_encrypted)
    arr_encrypted = arnold_cat_map(arr)
    arnold_encrypted = Image.fromarray(arr_encrypted)
    show_image(arnold_encrypted, "Arnold Cat Map Encrypted")

def logistic_map(x, r=3.9):
    return r * x * (1 - x)

def chaotic_sequence(seed, length):
    x = seed
    seq = []
    for _ in range(length):
        x = logistic_map(x)
        seq.append(x)
    return np.array(seq)

def apply_diffusion():
    global arnold_encrypted, diffused_image
    if arnold_encrypted is None:
        black_popup("Warning", "Perform Arnold Cat Map Encryption first", "yellow")
        return

    arr = np.array(arnold_encrypted)
    flat = arr.flatten()
    key_seq = chaotic_sequence(0.5, len(flat))
    diffused = np.array([flat[i] ^ int(255 * key_seq[i]) for i in range(len(flat))]).reshape(arr.shape).astype(np.uint8)
    diffused_image = Image.fromarray(diffused)
    show_image(diffused_image, "Diffused Image")
    black_popup("Success", "Encryption Done!", "green")

# ---------------- Decryption Functions ----------------
def reverse_diffusion():
    global diffused_image, recovered_image
    if diffused_image is None:
        black_popup("Warning", "Perform Diffusion first", "yellow")
        return

    def proceed_decryption():
        global recovered_image
        arr = np.array(diffused_image)
        flat = arr.flatten()
        key_seq = chaotic_sequence(0.5, len(flat))
        reversed_arr = np.array([flat[i] ^ int(255 * key_seq[i]) for i in range(len(flat))]).reshape(arr.shape).astype(np.uint8)
        recovered_image = Image.fromarray(reversed_arr)
        show_image(recovered_image, "Reverse Diffused Image")
        black_popup("Success", "Decryption is Ready!", "red")  # 🔴 CHANGED TO RED

    ask_key_for_decryption(proceed_decryption)

def decrypt_arnold_cat():
    global recovered_image
    if recovered_image is None:
        black_popup("Warning", "Perform Reverse Diffusion first", "yellow")
        return
    arr = np.array(recovered_image)
    arr_decrypted = arnold_cat_map_decrypt(arr)
    recovered_image = Image.fromarray(arr_decrypted)
    show_image(recovered_image, "Arnold Cat Map Decrypted")

def reverse_zeta_z():
    global recovered_image, recovered_image_final
    if recovered_image is None:
        black_popup("Warning", "Perform Arnold Cat Map Decryption first", "yellow")
        return

    width, height = recovered_image.size
    pixels = list(recovered_image.getdata())

    def zeta_z_scan(width, height):
        pattern = []
        for d in range(width + height - 1):
            if d % 2 == 0:
                for x in range(min(d, width - 1), max(0, d - height + 1) - 1, -1):
                    pattern.append((x, d - x))
            else:
                for y in range(min(d, height - 1), max(0, d - width + 1) - 1, -1):
                    pattern.append((d - y, y))
        return pattern

    scan_pattern = zeta_z_scan(width, height)
    original_pixels = [(0, 0, 0)] * (width * height)
    for i, (x, y) in enumerate(scan_pattern):
        original_pixels[y * width + x] = pixels[i]

    recovered_image_final = Image.new('RGB', (width, height))
    recovered_image_final.putdata(original_pixels)
    show_image(recovered_image_final, "Original Image Recovered")

def save_image():
    if label.image is None:
        black_popup("Warning", "No image to save", "yellow")
        return
    path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG files", "*.png")])
    if path:
        label.image._PhotoImage__photo.write(path, format="png")
        black_popup("Saved", f"Image saved to {path}", "white")

# ---------------- UI Buttons ----------------
def create_button(frame, text, command, color):
    return tk.Button(frame, text=text, command=command,
                     bg=color, fg="white", font=("Helvetica", 12, "bold"),
                     width=20, height=2)

# Left = Encryption
tk.Label(left_frame, text="Encryption Steps", font=("Helvetica", 20, "bold"), bg="black", fg="white").pack(pady=50)
create_button(left_frame, "Browse Image", browse_image, "green").pack(pady=40)
create_button(left_frame, "Zeta-Z Scan Encryption", lambda: ask_key_for_encryption(zeta_z_operation), "green").pack(pady=40)
create_button(left_frame, "Arnold Cat Map Encryption", encrypt_arnold_cat, "green").pack(pady=40)
create_button(left_frame, "Diffusion Operation", apply_diffusion, "green").pack(pady=40)

# Right = Decryption
tk.Label(right_frame, text="Decryption Steps", font=("Helvetica", 20, "bold"), bg="black", fg="white").pack(pady=50)
create_button(right_frame, "Reverse Diffusion", reverse_diffusion, "red").pack(pady=40)
create_button(right_frame, "Arnold Cat Map Decryption", decrypt_arnold_cat, "red").pack(pady=40)
create_button(right_frame, "Reverse Zeta-Z Scan", reverse_zeta_z, "red").pack(pady=40)
create_button(right_frame, "Save Current Image", save_image, "red").pack(pady=40)

root.mainloop()
