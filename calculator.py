import tkinter as tk
import math

root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("350x450")

entry = tk.Entry(root, width=30, font=("Arial",16), borderwidth=5)
entry.grid(row=0, column=0, columnspan=5, padx=10, pady=10)

def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def sin():
    result = math.sin(math.radians(float(entry.get())))
    entry.delete(0, tk.END)
    entry.insert(0, result)

def cos():
    result = math.cos(math.radians(float(entry.get())))
    entry.delete(0, tk.END)
    entry.insert(0, result)

def tan():
    result = math.tan(math.radians(float(entry.get())))
    entry.delete(0, tk.END)
    entry.insert(0, result)

def sqrt():
    result = math.sqrt(float(entry.get()))
    entry.delete(0, tk.END)
    entry.insert(0, result)

buttons = [
('7',1,0),('8',1,1),('9',1,2),('/',1,3),
('4',2,0),('5',2,1),('6',2,2),('*',2,3),
('1',3,0),('2',3,1),('3',3,2),('-',3,3),
('0',4,0),('.',4,1),('+',4,2),('=',4,3)
]

for (text,row,col) in buttons:
    if text == "=":
        tk.Button(root,text=text,width=6,height=2,command=calculate).grid(row=row,column=col)
    else:
        tk.Button(root,text=text,width=6,height=2,
                  command=lambda t=text: click(t)).grid(row=row,column=col)

tk.Button(root,text="sin",width=6,height=2,command=sin).grid(row=5,column=0)
tk.Button(root,text="cos",width=6,height=2,command=cos).grid(row=5,column=1)
tk.Button(root,text="tan",width=6,height=2,command=tan).grid(row=5,column=2)
tk.Button(root,text="√",width=6,height=2,command=sqrt).grid(row=5,column=3)

tk.Button(root,text="Clear",width=26,height=2,command=clear).grid(row=6,column=0,columnspan=4)

# ENTER KEY SUPPORT
root.bind('<Return>', lambda event: calculate())

root.mainloop()