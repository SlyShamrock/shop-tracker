import openpyxl
import pandas as pd
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
from openpyxl_image_loader import SheetImageLoader

#read excel file
excel_filepath = "excel/for_coding_usable.xlsx"
df = pd.read_excel(excel_filepath, sheet_name='Sheet1')
#for image reading
image_cache = {}

def preload():
    print("Pre-loading images...")
    try:
        wb = openpyxl.load_workbook("excel/for_coding_usable.xlsx")
        sheet = wb['Sheet1']
        loader = SheetImageLoader(sheet)

        for index, row in df.iterrows():
            name = row['Name']
            excel_row = index + 2
            image_cell = f"B{excel_row}"

            if loader.image_in(image_cell):
                pil_img = loader.get(image_cell)
                pil_img = pil_img.resize((150,150))
                image_cache[name] = ImageTk.PhotoImage(pil_img)
        
        wb.close()
        print(f"Successfully cached {len(image_cache)} images.")
    except Exception as e:
        print(f"Pre-load failed: {e}")
    

#create new window on selection
def open_window(event):
    selected_name = name_combo.get()
    new_window = tk.Toplevel(root)
    new_window.title(f"{selected_name} Info")
    new_window.geometry("300x400")
    item_info = df[df['Name'] == selected_name].index[0]

    if selected_name in image_cache:
        tk_img = image_cache[selected_name]
        img_label = tk.Label(new_window, image=tk_img)
        img_label.image = tk_img
        img_label.pack(pady=10)
    else:   
        tk.Label(new_window, text= "No Image Found").pack()
    #for text display
    row_data = df.iloc[item_info]
    tk.Label(new_window, text=f"Name: {row_data['Name']}").pack()
    tk.Label(new_window, text=f"Weight (Oz): {row_data['Weight (Oz)']}").pack()
    tk.Label(new_window, text=f"Price: {row_data['Price']}").pack()
    tk.Label(new_window, text=f"NPC: {row_data['NPC']}").pack()
    tk.Label(new_window, text=f"Location: {row_data['Location']}").pack()
    tk.Label(new_window, text=f"Imbuable/Outfit: {row_data['Imbuable/Outfit?']}").pack()
    #leave this for now -- tk.Label(new_window, text=f"Dropped By: {item_info['Dropped By']}").pack()
    
    #close window button
    tk.Button(new_window, text="Close", command=new_window.destroy).pack(pady=20)

#dropdown heading choices
names = df['Name'].dropna().unique().tolist()

#create dropdown choices
def create_dropdown(label, row, values):
    tk.Label(root, text=label).grid(row=row, column=0, padx=10, pady=10, sticky="w")
    combo = ttk.Combobox(root, values=values, state="readonly")
    combo.grid(row=row, column=1, padx=10, pady=10)
    return combo

#initial window
root = tk.Tk()
root.title("Shop Tracker")

#dropdown header
name_combo = create_dropdown("Item Name:", 0, names)

#event for opening new window
name_combo.bind("<<ComboboxSelected>>", open_window)

preload()
root.mainloop()

# simple debug output to confirm program reached end when run from terminal
print("GUI started")
    
