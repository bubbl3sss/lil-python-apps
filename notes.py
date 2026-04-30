from tkinter.filedialog import *
import tkinter as tk

def saveFile():
    newfile = asksaveasfile(mode = 'w', filetype=[('text files', '.txt')])
    if newfile is None:
        return
    text = str(entry.get(1.0, tk.END))
    newfile.write(text)
    newfile.close()

def openFile():
    file = askopenfile(mode = 'r', filetype=[('text files', '.txt')])
    if file is not None:
        content = file.read()
    entry.insert(tk.INSERT, content)

def clearFile():
    entry.delete(1.0, tk.END)



canvas = tk.Tk()
canvas.geometry("400x600")
canvas.title("notepad")
canvas.config(bg="white")

top = tk.Frame(canvas)
top.pack(padx = 10, pady = 5, anchor = 'nw')
bfont = ("Playfair Display", 14, "bold")

b1 = tk.Button(canvas, text = "open note", bg = "white", command = openFile)
b1.pack(side="left", in_= top)

b2 = tk.Button(canvas, text = "save note", bg = "white", command = saveFile)
b2.pack(side="left", in_= top)

b3 = tk.Button(canvas, text = "clear note", bg = "white", command = clearFile)
b3.pack(side="left", in_= top)

b4 = tk.Button(canvas, text = "exit note", bg = "white", command = exit)
b4.pack(side="left", in_= top)

entry = tk.Text(canvas, wrap=tk.WORD, bg= "pink", font = bfont)
entry.pack(padx= 10, pady= 5, expand = tk.TRUE, fill = tk.BOTH)

canvas.mainloop()

