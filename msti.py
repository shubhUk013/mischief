from tkinter import *
from tkinter import messagebox
root = Tk()

root.title("hello buddy")
root.geometry("1092x1080")

label = Label(root , text = "type you want to send  ")
label.pack(side=LEFT)

def click():
	while(TRUE):
		messagebox.showwarning(message = "you fucked upp")

button = Button(root,text = "send",command=click,padx =10,pady=10,bd=10)
button.pack(side=LEFT)

root.mainloop()
