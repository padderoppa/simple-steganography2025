from tkinter import *
from tkinter import filedialog
from tkinter import messagebox
import tkinter as tk
from PIL import Image, ImageTk
import os
from stegano import lsb

root = Tk()
root.title("Steganography - Hide a secret text from message in an image")
root.geometry("700x500+150+180")
root.resizable(False, False)
root.configure(bg="#2f4155")


def showimage():
    global filename
    filename = filedialog.askopenfilename(
        initialdir=os.getcwdb(),
        title='Select Image File',
        filetypes=(("PNG files", "*.png"), ("JPG files", "*.jpg"), ("All files", "*.*"))
    )
    
    if filename.lower().endswith(('.png', '.jpg')):
        img = Image.open(filename)
        img = ImageTk.PhotoImage(img)
        lbl.configure(image=img, width=250, height=250)
        lbl.image = img
        # Add delete button 
        delete_button.place(x=300, y=10)  # Adjust position
    else:
        messagebox.showerror("Error", "Please select an image file (PNG or JPG) only.")

def delete_image():
    lbl.configure(image="")
    delete_button.place_forget()

def Hide():
    global filename
    if 'filename' in globals() and lbl['image'] and text1.get(1.0, "end-1c").strip():
        message = text1.get(1.0, END).strip()
        secret = lsb.hide(str(filename), message)
        messagebox.showinfo("Success", "The Data is now hidden")
    elif not 'filename' in globals() or not lbl['image']:
        messagebox.showerror("Error", "Open an Image first before hiding data.")
    else:
        messagebox.showerror("Error", "Enter some text before hiding data.")

def Show():
    global filename
    if 'filename' in globals() and lbl['image']:
        try:
            clear_message = lsb.reveal(filename)
            text1.delete(1.0, END)
            text1.insert(END, clear_message)
            messagebox.showinfo("Success", "Data has been revealed")
        except IndexError:
            messagebox.showerror("Error", "The image has no text yet.")
    else:
        messagebox.showerror("Error", "Select an Image first.")

def save_as():
    global filename
    if 'filename' in globals() and lbl['image'] and text1.get(1.0, "end-1c").strip():
        secret = lsb.hide(str(filename), text1.get(1.0, END).strip())
        save_path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=(("PNG files", "*.png"), ("All files", "*.*")))
        
        if save_path:
            secret.save(save_path)
            messagebox.showinfo("Success", "Image has been saved")
    elif not 'filename' in globals() or not lbl['image']:
        messagebox.showerror("Error", "Open an Image first before saving.")
    else:
        messagebox.showerror("Error", "Enter some text before saving.")


#icon
image_icon=PhotoImage(file="logo.png")
root.iconphoto(False,image_icon)

#logo
logo=PhotoImage(file="logo.png")
Label(root,image=logo,bg="#2f4155"). place(x=10,y=0)

Label(root,text="STEG++",bg="#2f4155",fg="white",font="arial 25 bold").place(x=100,y=20)


f = Frame(root, bd=3, bg="black", width=340, height=280, relief=GROOVE)
f.place(x=10, y=80)

lbl = Label(f, bg="black")
lbl.place(x=40, y=10)

lbl=Label(f,bg="black")
lbl.place(x=40,y=10)

# Create a delete button in the top right corner of the first frame
delete_button = Button(f, text="Delete", command=delete_image)

#second frame
frame2=Frame(root,bd=3,width=340,height=280,bg="white",relief=GROOVE)
frame2.place(x=350,y=80)

text1=Text(frame2,font="Robot 20",bg="white",fg="black",relief=GROOVE,wrap=WORD)
text1.place(x=0,y=0,width=320,height=295)

scrollbar1=Scrollbar(frame2)
scrollbar1.place(x=320,y=0,height=300)

scrollbar1.configure(command=text1.yview)
text1.configure(yscrollcommand=scrollbar1.set)

#third frame
frame3=Frame(root,bd=3,bg="#2f4155",width=330,height=100,relief=GROOVE)
frame3.place(x=10,y=370)

Button(frame3,text="Open Image", width=10,height=2,font="arial 14 bold",command=showimage).place(x=20,y=30)
Button(frame3, text="Save as", width=10, height=2, font="arial 14 bold", command=save_as).place(x=180, y=30)
Label(frame3,text="Picture Image, Photo FIle",bg="#2f4155",fg="white").place(x=20,y=5)

#third fourth
frame4=Frame(root,bd=3,bg="#2f4155",width=330,height=100,relief=GROOVE)
frame4.place(x=360,y=370)

Button(frame4,text="Hide Data",width=10,height=2,font="arial 14 bold",command=Hide).place(x=20,y=30)
Button(frame4,text="Show Data",width=10,height=2,font="arial 14 bold",command=Show).place(x=180,y=30)
Label(frame4,text="Picture Image, Photo FIle",bg="#2f4155",fg="white").place(x=20,y=5)


root.mainloop()