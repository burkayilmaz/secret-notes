

from tkinter import *


window = Tk()
window.title("TOP SECRET")
window.minsize(400 , 600)
window.config(padx= 30, pady= 30)

file_label = Label(text="Enter your file name")
file_label.pack()

file_entry =Entry(width= 20)
file_entry.pack()

secret_label = Label(text="Enter your secret")
secret_label.pack()

secret_text = Text(width= 30, height= 25)
secret_text.config(padx=20, pady=15)
secret_text.pack()

master_label = Label(text="Enter master key")
master_label.pack()

master_entry = Entry(width= 25)
master_entry.pack()

save_button = Button(text="Save & Encrypt")
save_button.config(padx=5, pady=5)
save_button.pack()

dec_button = Button(text="Decrypt")
dec_button.config(padx=5, pady=5)
dec_button.pack()


window.mainloop()