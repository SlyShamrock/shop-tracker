import pandas as pd
import tkinter as tk
from tkinter import ttk

#read excel file
excel_filepath = "excel/for_coding_usable.xlsx"
df = pd.read_excel(excel_filepath, sheet_name='Sheet1')

#dropdown heading choices
names = df['Name'].dropna().unique().tolist()

#initial window
root = tk.Tk()
root.title("Shop Tracker")

#track variable changes
clicked = tk.StringVar()

#create dropdown choices
def create_dropdown(label, row, values):
    tk.Label(root, text=label).grid(row=row, column=0, padx=10, pady=10, sticky="w")
    combo = ttk.Combobox(root, values=values, state="readonly")
    combo.grid(row=row, column=1, padx=10, pady=10)
    return combo

#create new window on selection
def open_window(event):
    selected_name = name_combo.get()
    item_info = df[df['Name'] == selected_name].iloc[0]
    new_window = tk.Toplevel(root)
    new_window.title(f"{selected_name} Info")
    new_window.geometry("300x200")
    tk.Label(new_window, text=f"Name: {item_info['Name']}").pack()
    tk.Label(new_window, text=f"Weight (Oz): {item_info['Weight (Oz)']}").pack()
    tk.Label(new_window, text=f"Price: {item_info['Price']}").pack()
    tk.Label(new_window, text=f"NPC: {item_info['NPC']}").pack()
    tk.Label(new_window, text=f"Location: {item_info['Location']}").pack()
    
    #close window button
    tk.Button(new_window, text="Close", command=new_window.destroy).pack(pady=20)

#dropdown header
name_combo = create_dropdown("Item Name:", 0, names)

#event for opening new window
name_combo.bind("<<ComboboxSelected>>", open_window)

root.mainloop()

# simple debug output to confirm program reached end when run from terminal
print("GUI started")
    
