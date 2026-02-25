

from tkinter import *
from PIL import ImageTk, Image
from tkinter import messagebox

def save_and_encrypt():
    file_name = file_entry.get()
    secret_note = secret_text.get(1.0, END).strip()
    master_key = master_entry.get()

    if len(file_name) == 0 or len(secret_note) == 0 or len(master_key) == 0:
        messagebox.showerror(title="Missing Info", message="Please enter all required information.")
    else:
        messagebox.showinfo(title="Congratulations", message="Your information has been saved")

window = Tk()
window.title("TOP SECRET")
#window.minsize(400 , 600)
window.config(padx= 30, pady= 30)

img_open = Image.open("secret.png")
resized_img = img_open.resize((100, 100), Image.LANCZOS)
img = ImageTk.PhotoImage(resized_img)

image_label = Label(window, image=img)
image_label.image = img
image_label.pack()

file_label = Label(text="Enter your file name")
file_label.pack(pady=(5, 5))

file_entry =Entry(width= 20)
file_entry.pack()

secret_label = Label(text="Enter your secret")
secret_label.pack(pady=(5, 5))

secret_text = Text(width= 30, height= 25)
secret_text.config(padx=20, pady=15)
secret_text.pack()

master_label = Label(text="Enter master key")
master_label.pack(pady=(5, 5))

master_entry = Entry(width= 25)
master_entry.pack(pady=(5, 5))


save_button = Button(text="Save & Encrypt", command=save_and_encrypt)
save_button.pack()

dec_button = Button(text="Decrypt")
dec_button.pack()




window.mainloop()