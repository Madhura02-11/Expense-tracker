import tkinter as tk                #Tkinter library for GUI.
from tkinter import ttk, messagebox #(Better design,POP UP message)
from datetime import datetime       #It checks if date format is correct
import os                           #Used for File handling

FILE_NAME = "expenses.txt"          #This is a variable that stores the name of the file.
expenses = []                       #This creates an empty list

def is_valid_date(date_text):       #This function is used to check the format of enterd date is correct or not 
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False
    
def load_expenses():                #It loads saved expenses from the file and displays them in the GUI table.
    if not os.path.exists(FILE_NAME):  #Check if file exists
        return

    with open(FILE_NAME, "r") as file:    #Open the file and read line by line
        for line in file:
            date, category, amount = line.strip().split(",")           #split data
            expenses.append((date, category, float(amount)))           #append data into file
            tree.insert("", tk.END, values=(date, category, amount))   #insert in GUI

    update_summary()          #Update the labels in GUI

def save_expenses():             #It saves all expense data from the list into a file.
    with open(FILE_NAME, "w") as file:   #Open file in write mode
        for exp in expenses:             #Goes through each record stored in the expenses list
            file.write(f"{exp[0]},{exp[1]},{exp[2]}\n")

def add_expense():                 #It takes user input, validates it, and adds a new expense to the list, table, and file.
    amount = entry_amount.get()    #Reads values from input fields (Entry boxes)
    category = entry_category.get()
    date = entry_date.get()
    if not amount or not category or not date:
        messagebox.showerror("Error", "All fields are required")
        return
    if not is_valid_date(date):           #Calls your date validation function  
        messagebox.showerror("Error", "Invalid Date Format (YYYY-MM-DD)")
        return
    try:
        amount = float(amount)            #Converts amount from string → float
    except:                               #If conversion fails:
        messagebox.showerror("Error", "Amount must be a number")
        return
    record = (date, category, amount)    #Creates a tuple storing one expense
    expenses.append(record)              #Adds record to expenses list
    tree.insert("", tk.END, values=record)  #Adds new row to GUI table
    save_expenses()                      #Saves updated list into file
    clear_fields()                       #Empties all entry boxes after adding
    update_summary()

def delete_selected():             #It deletes the selected expense(s) from the table, list, and file.
    selected = tree.selection()    #Gets the selected item(s) from the table (Treeview)
    if not selected:
        return
    for item in selected:         #Loop through selected items
        values = tree.item(item, "values")     #Retrieves data from selected row
        record = (values[0], values[1], float(values[2]))    #Converts data into same format as stored in expenses list
        if record in expenses:
            expenses.remove(record)
        tree.delete(item)             #delete row from GUI
    save_expenses()                   #Update the file after deletion 
    update_summary()

def clear_fields():               #it clears (empties) all input fields after adding an expense.
    entry_amount.delete(0, tk.END)
    entry_category.delete(0, tk.END)
    entry_date.delete(0, tk.END)

def update_summary():            #It calculates and displays total expense and number of entries in the GUI.
    total = sum(exp[2] for exp in expenses)    #Calculate total expense
    label_total.config(text=f"Total: {total}") #Update Total Label
    label_count.config(text=f"Entries: {len(expenses)}")  #Count number of entries

root = tk.Tk()
root.title("Expense Tracker")
root.geometry("650x300")

frame_left = tk.Frame(root, padx=10, pady=10)
frame_left.grid(row=0, column=0, sticky="ns")

tk.Label(frame_left, text="Add Expense").grid(row=0, column=0, columnspan=2)

tk.Label(frame_left, text="Amount").grid(row=1, column=0, sticky="w")
entry_amount = tk.Entry(frame_left)
entry_amount.grid(row=1, column=1)

tk.Label(frame_left, text="Category").grid(row=2, column=0, sticky="w")
entry_category = tk.Entry(frame_left)
entry_category.grid(row=2, column=1)

tk.Label(frame_left, text="Date (YYYY-MM-DD)").grid(row=3, column=0, sticky="w")
entry_date = tk.Entry(frame_left)
entry_date.grid(row=3, column=1)

tk.Button(frame_left, text="Add", command=add_expense).grid(row=4, column=0, columnspan=2, pady=5)
tk.Button(frame_left, text="Delete Selected", command=delete_selected).grid(row=5, column=0, columnspan=2)

tk.Label(frame_left, text="Summary").grid(row=6, column=0, columnspan=2, pady=10)

label_total = tk.Label(frame_left, text="Total: 0")
label_total.grid(row=7, column=0, columnspan=2)

label_count = tk.Label(frame_left, text="Entries: 0")
label_count.grid(row=8, column=0, columnspan=2)

frame_right = tk.Frame(root)
frame_right.grid(row=0, column=1)

columns = ("Date", "Category", "Amount")
tree = ttk.Treeview(frame_right, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=120)

tree.pack()
load_expenses()
root.mainloop()