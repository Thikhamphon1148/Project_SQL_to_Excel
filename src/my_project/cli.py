import sys
import tkinter as tk
from tkinter import filedialog

def ask_table(allowed_tables):
    print("=== SQL to Excel Exporter ===")
    print("\nเลือกตารางที่ต้องการ Export เป็น Excel:")
    for i, table in enumerate(allowed_tables, start=1):
        print(f"{i}. {table}")
    while True:
        choice = input("\nกรุณาเลือกหมายเลขตาราง: ")
        if choice.isdigit() and 1 <= int(choice) <= len(allowed_tables):
            index = int(choice) - 1
            return allowed_tables[index]
        
    
        print("หมายเลขที่เลือกไม่ถูกต้อง กรุณาลองอีกครั้ง.")
def show_status(step, total, message):
    print(f"[{step}/{total}] {message}")
def show_result(row_count, file_path):
    print(f"\nExport สำเร็จ! จำนวนแถวที่ Export: {row_count}")
    print(f"ไฟล์ Excel ถูกบันทึกที่: {file_path}")

def ask_save_path():
    root = tk.Tk()
    root.withdraw() 
    while True:
        # Hide the main window
        file_path = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx")],
            title="เลือกที่เก็บไฟล์ Excel"
        )
        if file_path:
            return file_path
        else:
            choice = input("ต้องการลองใหม่ไหม? (y/n): ")
            if choice.lower() != "y":
                sys.exit(0)