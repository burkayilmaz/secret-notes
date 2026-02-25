

from tkinter import *
from PIL import ImageTk, Image
from tkinter import messagebox
import base64

def encode(key, clear):
    enc = []
    for i in range(len(clear)):
        key_c = key[i % len(key)]
        enc_c = chr((ord(clear[i]) + ord(key_c)) % 256)
        enc.append(enc_c)
    return base64.urlsafe_b64encode("".join(enc).encode()).decode()

def decode(key, enc):
    dec = []
    enc = base64.urlsafe_b64decode(enc).decode()
    for i in range(len(enc)):
        key_c = key[i % len(key)]
        dec_c = chr((256 + ord(enc[i]) - ord(key_c)) % 256)
        dec.append(dec_c)
    return "".join(dec)



def save_and_encrypt():
    file_name = file_entry.get().strip()
    secret_note = secret_text.get(1.0, END).strip()
    master_key = master_entry.get().strip()

    if not file_name or not secret_note or not master_key:
        messagebox.showerror("Error", "Please fill all required fields")
    else:
        encrypted_message = encode(master_key, secret_note)

        try:
            with open("my_secrets.txt", "a") as data_file:
                data_file.write(f"\nTitle: {file_name}\nSecret: {encrypted_message}\n")

                file_entry.delete(0, END)
                master_entry.delete(0, END)
                secret_text.delete(1.0, END)
                messagebox.showinfo(title="Success", message="Your note has been encrypted and saved")

        except Exception as e:
            messagebox.showerror("Error", f"File error: {e}")

def decrypt_notes():
    encrypted_message = secret_text.get("1.0", END).strip()
    master_key = master_entry.get().strip()

    if not encrypted_message or not master_key:
        messagebox.showwarning(title="Error!", message="Please enter encrypted file and master key.")
    else:
        try:
            decrypted_message = decode(master_key, encrypted_message)
            secret_text.delete("1.0", END)
            secret_text.insert("1.0", decrypted_message)
        except Exception:
            messagebox.showerror(title="Error", message="PLease enter right encrypted file and master key.")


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

dec_button = Button(text="Decrypt", command=decrypt_notes)
dec_button.pack()




window.mainloop()