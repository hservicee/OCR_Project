import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import easyocr
import cv2
import os

reader = easyocr.Reader(['vi', 'en'])

current_text = ""

def open_image():
    global current_text

    file_path = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.png *.jpg *.jpeg")]
    )

    if not file_path:
        return

    img = Image.open(file_path)
    img.thumbnail((400, 400))

    photo = ImageTk.PhotoImage(img)

    image_label.config(image=photo)
    image_label.image = photo

    result = reader.readtext(file_path)

    current_text = "\n".join([item[1] for item in result])

    text_box.delete("1.0", tk.END)
    text_box.insert(tk.END, current_text)

def save_txt():
    global current_text

    if not current_text:
        messagebox.showwarning("Thông báo", "Chưa có dữ liệu OCR")
        return

    os.makedirs("output", exist_ok=True)

    with open(
        "output/result.txt",
        "w",
        encoding="utf-8"
    ) as f:
        f.write(current_text)

    messagebox.showinfo(
        "Thành công",
        "Đã lưu output/result.txt"
    )

root = tk.Tk()
root.title("OCR OpenCV Project")
root.geometry("900x600")

title = tk.Label(
    root,
    text="PHẦN MỀM NHẬN DIỆN VĂN BẢN TỪ ẢNH",
    font=("Arial", 16, "bold")
)
title.pack(pady=10)

btn_frame = tk.Frame(root)
btn_frame.pack()

open_btn = tk.Button(
    btn_frame,
    text="Chọn ảnh",
    command=open_image
)
open_btn.pack(side=tk.LEFT, padx=10)

save_btn = tk.Button(
    btn_frame,
    text="Lưu TXT",
    command=save_txt
)
save_btn.pack(side=tk.LEFT)

main_frame = tk.Frame(root)
main_frame.pack(fill="both", expand=True)

image_label = tk.Label(main_frame)
image_label.pack(side=tk.LEFT, padx=20)

text_box = tk.Text(
    main_frame,
    width=50,
    height=25
)
text_box.pack(side=tk.RIGHT, padx=20)

root.mainloop()
