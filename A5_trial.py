import tkinter as tk
from tkinter import filedialog, messagebox, PhotoImage
from PIL import Image, ImageTk
import numpy as np
import os
import cv2
import threading

root = tk.Tk()
root.title("Image Encryption & Decryption App")
root.geometry("900x700")

# Define global variables
original_image = None
cipher_image = None

# Create a label to display the background image
bg_img = PhotoImage(file="images1.png")  # Replace with your background image
bg_label = tk.Label(root, image=bg_img)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# Create a label to display the images
label = tk.Label(root)
label.place(x=50, y=130)

image_status_label = tk.Label(root, font=("Helvetica", 20, "italic"))
image_status_label.place(x=160, y=650)

# Function to browse and display the selected image
def browse_image():
    global original_image
    file_path = filedialog.askopenfilename(title="Select Image", filetypes=[("Image Files", "*.png *.jpg *.jpeg")])
    if file_path:
        original_image = Image.open(file_path)
        original_image.thumbnail((500, 300))  # Resize image to fit the canvas
        original_image = original_image.resize((512, 512))  # Custom size: (width, height)
        photo = ImageTk.PhotoImage(original_image)  # Convert image to PhotoImage
        label.config(image=photo)  # Update the label with the new image
        label.image = photo  # Keep a reference to the image to prevent it from being garbage collected
        image_status_label.config(text="Original Image")

# Perform Zeta-Z scan encryption in a thread
def zeta_z_operation_thread():
    threading.Thread(target=zeta_z_operation).start()

# Zeta-Z operation (encryption)
def zeta_z_operation():
    global original_image
    if original_image:
        width, height = original_image.size
        pixels = list(original_image.getdata())

        def zeta_z_scan(width, height):
            scan_pattern = []
            for d in range(width + height - 1):
                if d % 2 == 0:  # Even diagonals
                    for x in range(min(d, width - 1), max(0, d - height + 1) - 1, -1):
                        scan_pattern.append((x, d - x))
                else:  # Odd diagonals
                    for y in range(min(d, height - 1), max(0, d - width + 1) - 1, -1):
                        scan_pattern.append((d - y, y))
            return scan_pattern

        scan_pattern = zeta_z_scan(width, height)
        rearranged_pixels = [pixels[y * width + x] for x, y in scan_pattern]
        encrypted_image = Image.new('RGB', (width, height))
        encrypted_image.putdata(rearranged_pixels)

        # Save and display the encrypted image
        encrypted_image.save("zeta_z_encrypted.png")
        photo = ImageTk.PhotoImage(encrypted_image)
        label.config(image=photo)
        label.image = photo
        image_status_label.config(text="Zeta-Z Encrypted Image")

# Perform Arnold Cat Map encryption in a thread
def arnold_cat_map_thread(file_path):
    threading.Thread(target=encrypt_image1, args=(file_path,)).start()

# Arnold Cat Map encryption
def encrypt_image1(file_path):
    try:
        image = Image.open(file_path)
        image_array = np.array(image)
        encrypted_image = arnold_cat_map(image_array, iterations=50)

        save_path = "arnold_encrypted.png"
        encrypted_image_pil = Image.fromarray(encrypted_image)
        encrypted_image_pil.save(save_path)

        # Display the encrypted image
        encrypted_image_tk = ImageTk.PhotoImage(encrypted_image_pil)
        label.config(image=encrypted_image_tk)
        label.image = encrypted_image_tk
        image_status_label.config(text="Arnold Cat Map Encrypted Image")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {str(e)}")

# Arnold Cat Map logic
def arnold_cat_map(image, iterations):
    height, width = image.shape[:2]
    encrypted_image = np.zeros_like(image)
    for _ in range(iterations):
        for y in range(height):
            for x in range(width):
                new_x = (2 * x + y) % width
                new_y = (x + y) % height
                encrypted_image[new_y, new_x] = image[y, x]
        image = encrypted_image.copy()
    return encrypted_image

# Perform decryption in a thread
def decrypt_thread(file_path):
    threading.Thread(target=decrypt_image, args=(file_path,)).start()

# Decrypt using Arnold Cat Map
def decrypt_image(file_path):
    try:
        encrypted_image = Image.open(file_path)
        encrypted_array = np.array(encrypted_image)
        decrypted_image = arnold_cat_map_decrypt(encrypted_array, iterations=50)

        save_path = "arnold_decrypted.png"
        decrypted_image_pil = Image.fromarray(decrypted_image)
        decrypted_image_pil.save(save_path)

        # Display the decrypted image
        decrypted_photo = ImageTk.PhotoImage(decrypted_image_pil)
        label.config(image=decrypted_photo)
        label.image = decrypted_photo
        image_status_label.config(text="Decrypted Image")
    except Exception as e:
        messagebox.showerror("Error", f"An error occurred: {str(e)}")

# Arnold Cat Map decryption logic
def arnold_cat_map_decrypt(image, iterations):
    height, width = image.shape[:2]
    decrypted_image = np.zeros_like(image)
    for _ in range(iterations):
        for y in range(height):
            for x in range(width):
                new_x = (x - y) % width
                new_y = (-x + 2 * y) % height
                decrypted_image[new_y, new_x] = image[y, x]
        image = decrypted_image.copy()
    return decrypted_image

# Create UI components
browse_button = tk.Button(root, text="Browse Image", command=browse_image, width=20, height=2)
browse_button.pack(pady=10)

encrypt_zeta_button = tk.Button(root, text="Zeta-Z Encrypt", command=zeta_z_operation_thread, width=20, height=2)
encrypt_zeta_button.pack(pady=10)

encrypt_arnold_button = tk.Button(root, text="Arnold Cat Map Encrypt", command=lambda: arnold_cat_map_thread("zeta_z_encrypted.png"), width=20, height=2)
encrypt_arnold_button.pack(pady=10)

decrypt_button = tk.Button(root, text="Decrypt Arnold", command=lambda: decrypt_thread("arnold_encrypted.png"), width=20, height=2)
decrypt_button.pack(pady=10)

root.mainloop()
