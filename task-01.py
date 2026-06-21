from tkinter import *
from tkinter import messagebox

tasks = []


def add_task():
    task = entry.get()

    if task == "":
        messagebox.showwarning("Warning", "Please enter a task.")
    else:
        tasks.append({"task": task, "done": False})
        update_listbox()
        entry.delete(0, END)


def update_listbox():
    listbox.delete(0, END)

    for i in range(len(tasks)):
        status = "✔" if tasks[i]["done"] else "✖"
        listbox.insert(END, f"{i+1}. {tasks[i]['task']} [{status}]")


def complete_task():
    try:
        index = listbox.curselection()[0]
        tasks[index]["done"] = True
        update_listbox()
    except:
        messagebox.showwarning("Warning", "Select a task first.")


def update_task():
    try:
        index = listbox.curselection()[0]
        new_task = entry.get()

        if new_task == "":
            messagebox.showwarning("Warning", "Enter new task.")
        else:
            tasks[index]["task"] = new_task
            update_listbox()
            entry.delete(0, END)
    except:
        messagebox.showwarning("Warning", "Select a task first.")


def delete_task():
    try:
        index = listbox.curselection()[0]
        tasks.pop(index)
        update_listbox()
    except:
        messagebox.showwarning("Warning", "Select a task first.")


root = Tk()
root.title("To-Do List")
root.geometry("450x400")

title = Label(root, text="To-Do List Application", font=("Arial", 16))
title.pack(pady=10)

entry = Entry(root, width=35, font=("Arial", 12))
entry.pack(pady=10)

listbox = Listbox(root, width=45, height=10, font=("Arial", 11))
listbox.pack(pady=10)

Button(root, text="Add Task", width=15, command=add_task).pack(pady=2)
Button(root, text="Mark Completed", width=15, command=complete_task).pack(pady=2)
Button(root, text="Update Task", width=15, command=update_task).pack(pady=2)
Button(root, text="Delete Task", width=15, command=delete_task).pack(pady=2)

root.mainloop()