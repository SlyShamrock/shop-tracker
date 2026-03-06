import pandas as pd
import tkinter as tk
from tkinter import ttk

excel_filepath = "excel/for_coding_usable.xlsx"
df = pd.read_excel(excel_filepath, sheet_name='Sheet1')

names = df['Name'].dropna().unique().tolist()
price = df['Price'].dropna().unique().tolist()
location = df['Location'].dropna().unique().tolist()
npc = df['NPC'].dropna().unique().tolist()

root = tk.Tk()
root.title("Shop Tracker")

clicked = tk.StringVar()

def create_dropdown(label, row, values):
    tk.Label(root, text=label).grid(row=row, column=0, padx=10, pady=10, sticky="w")
    combo = ttk.Combobox(root, values=values, state="readonly")
    combo.grid(row=row, column=1, padx=10, pady=10)
    return combo

name_combo = create_dropdown("Item Name:", 0, names)
location_combo = create_dropdown("City:", 2, location)
npc_combo = create_dropdown("NPC Name:", 3, npc)

root.mainloop()

# simple debug output to confirm program reached end when run from terminal
print("GUI started")
    
