import openpyxl
import pandas as pd
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
from openpyxl_image_loader import SheetImageLoader

#read excel file
excel_filepath = "excel/for_coding_usable.xlsx"
df = pd.read_excel(excel_filepath, sheet_name='Sheet1')
#for image reading
image_cache = {}

# cart tracking
sold_items = []
cart_total_value = 0.0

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
    new_window.geometry("300x600")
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
    tk.Label(new_window, text=f"Dropped By: {row_data['Dropped By']}", wraplength=200).pack()

    # sell amount and total
    quantity_var = tk.IntVar(value=1)
    try:
        price_value = float(row_data['Price'])
    except Exception:
        price_value = 0.0

    def update_total(*args):
        qty = quantity_var.get()
        total = price_value * qty
        total_label.config(text=f"Total value: {total:.2f}")

    def sell_item():
        qty = quantity_var.get()
        total = price_value * qty
        messagebox.showinfo(
            "Sell",
            f"Sold {qty} x {selected_name} for {total:.2f} total.")
        total_label.config(text=f"Total value: {total:.2f}")
        add_to_cart(f"{qty} x {selected_name} @ {price_value:.2f} = {total:.2f}", total)

    amount_frame = tk.Frame(new_window)
    amount_frame.pack(pady=8)
    tk.Label(amount_frame, text="Qty to sell:").pack(side="left")
    qty_spin = tk.Spinbox(amount_frame, from_=1, to=9999, width=6, textvariable=quantity_var, command=update_total)
    qty_spin.pack(side="left", padx=5)

    total_label = tk.Label(new_window, text="Total value: 0.00")
    total_label.pack()

    quantity_var.trace_add("write", update_total)

    tk.Button(new_window, text="Sell", command=sell_item).pack(pady=10)

    #close window button
    tk.Button(new_window, text="Close", command=new_window.destroy).pack(pady=10)

#dropdown heading choices
names = df['Name'].dropna().unique().tolist()

#create dropdown choices
def create_dropdown(label, row, values):
    tk.Label(root, text=label).grid(row=row, column=0, padx=10, pady=10, sticky="w")
    combo = ttk.Combobox(root, values=values, state="normal")
    combo.grid(row=row, column=1, padx=10, pady=10)
    return combo

def filter_names(event):
    typed = name_combo.get().strip().lower()
    if not typed:
        name_combo['values'] = names
    else:
        name_combo['values'] = [n for n in names if typed in n.lower()]

#initial window
root = tk.Tk()
root.title("Shop Tracker")

#dropdown header
name_combo = create_dropdown("Item Name:", 0, names)

# cart UI
cart_frame = tk.LabelFrame(root, text="Total Sold", padx=10, pady=10)
cart_frame.grid(row=1, column=0, columnspan=2, padx=10, pady=5, sticky="we")
cart_listbox = tk.Listbox(cart_frame, height=8, width=50)
cart_listbox.pack(side="top", fill="both", expand=True)
cart_total_label = tk.Label(cart_frame, text="Total Value: 0.00")
cart_total_label.pack(anchor="e")

# helper for cart updates

def add_to_cart(entry_text, amount):
    global sold_items, cart_total_value
    sold_items.append(entry_text)
    cart_total_value += amount
    cart_listbox.insert(tk.END, entry_text)
    cart_total_label.config(text=f"Total Value: {cart_total_value:.2f}")

#event for opening new window
name_combo.bind("<<ComboboxSelected>>", open_window)
name_combo.bind("<KeyRelease>", filter_names)

preload()
root.mainloop()

# simple debug output to confirm program reached end when run from terminal
print("GUI started")
    
