import tkinter as tk 
from tkinter import messagebox
#function to add task
def add_task():
    task = entry.get()
    if task!="":
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)
        messagebox.showinfo("Success!","Task added successfully!")
    else:
        messagebox.showwarning("Warning!","Please enter a task")    

#function to delete task
def del_task():
    selected = listbox.curselection()
    if selected:
        listbox.delete(selected)
        messagebox.showinfo("Success!","Task deleted successfully!")
    else:
        messagebox.showwarning("Warning!","Please enter a task")    

#create main window
window = tk.Tk()
window.title("TO-Do-List App")
window.geometry("500x500")

entry = tk.Entry(window, width =10)
entry.pack(pady=10)

#buttons
add_btn = tk.Button(window, text="Add Task", command=add_task, bg="lightblue")
add_btn.pack(pady=10)

del_btn = tk.Button(window, text="Delete Task", command=del_task, bg="lightgreen")
del_btn.pack(pady=5)

#listbox
listbox = tk.Listbox(window, width = 40, height = 10)
listbox.pack(pady=10)

#run the app
window.mainloop()