import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
import fitz  # PyMuPDF
import pytesseract
import threading
import os
from PIL import Image
import io

# --- CONFIGURATION ---
# UPDATE THIS PATH to point to your tesseract executable if it's not in your PATH
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

class OCRApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF OCR Tool - Enhanced")
        self.root.geometry("700x750")

        self.filepath = None

        # --- UI Elements ---
        
        # 1. File Selection
        self.btn_select = tk.Button(root, text="Select PDF File", command=self.select_file, height=2, bg="#4CAF50", fg="white", font=("Arial", 10, "bold"))
        self.btn_select.pack(pady=10, fill='x', padx=20)

        self.lbl_file = tk.Label(root, text="No file selected", fg="gray", font=("Arial", 9))
        self.lbl_file.pack(pady=5)

        # 2. Page Range Inputs
        frame_range = tk.Frame(root)
        frame_range.pack(pady=10)

        tk.Label(frame_range, text="Start Page:", font=("Arial", 9)).pack(side=tk.LEFT, padx=5)
        self.entry_start = tk.Entry(frame_range, width=5, font=("Arial", 10))
        self.entry_start.pack(side=tk.LEFT, padx=5)
        self.entry_start.insert(0, "1")

        tk.Label(frame_range, text="End Page:", font=("Arial", 9)).pack(side=tk.LEFT, padx=5)
        self.entry_end = tk.Entry(frame_range, width=5, font=("Arial", 10))
        self.entry_end.pack(side=tk.LEFT, padx=5)

        tk.Label(frame_range, text="(leave empty for all pages)", fg="gray", font=("Arial", 8)).pack(side=tk.LEFT, padx=5)

        # 3. Process Button
        self.btn_process = tk.Button(root, text="Extract Text", command=self.start_ocr_thread, bg="#2196F3", fg="white", font=("Arial", 10, "bold"), state=tk.DISABLED)
        self.btn_process.pack(pady=10)

        # 4. Progress Label
        self.lbl_progress = tk.Label(root, text="", fg="blue", font=("Arial", 9))
        self.lbl_progress.pack(pady=5)

        # 5. Output Area
        tk.Label(root, text="Extracted Text:", font=("Arial", 10, "bold")).pack(pady=(10, 0), anchor="w", padx=20)
        self.txt_output = scrolledtext.ScrolledText(root, wrap=tk.WORD, height=25, font=("Courier New", 9))
        self.txt_output.pack(padx=20, pady=5, fill="both", expand=True)

        # 6. Save Button
        self.btn_save = tk.Button(root, text="Save to File", command=self.save_output, bg="#FF9800", fg="white", font=("Arial", 9))
        self.btn_save.pack(pady=10)

    def select_file(self):
        filetypes = (('PDF files', '*.pdf'), ('All files', '*.*'))
        filename = filedialog.askopenfilename(title='Open a file', initialdir='/', filetypes=filetypes)
        
        if filename:
            self.filepath = filename
            self.lbl_file.config(text=f"Selected: {os.path.basename(filename)}", fg="black")
            self.btn_process.config(state=tk.NORMAL)

    def start_ocr_thread(self):
        # Run OCR in a separate thread to keep UI responsive
        threading.Thread(target=self.perform_ocr, daemon=True).start()

    def perform_ocr(self):
        if not self.filepath:
            return

        # Get Page Ranges
        try:
            start_page = int(self.entry_start.get())
            end_page_input = self.entry_end.get()
            
            # Open PDF to get total pages
            pdf_document = fitz.open(self.filepath)
            total_pages = len(pdf_document)
            
            # If end page is empty, process all pages from start_page
            if not end_page_input:
                end_page = total_pages
            else:
                end_page = int(end_page_input)

            if start_page < 1 or end_page < start_page or start_page > total_pages:
                pdf_document.close()
                messagebox.showerror("Error", f"Invalid page range. PDF has {total_pages} pages.")
                return
                
            # Adjust end_page if it exceeds total pages
            end_page = min(end_page, total_pages)
            
        except ValueError:
            messagebox.showerror("Error", "Page numbers must be integers.")
            return
        except Exception as e:
            messagebox.showerror("Error", f"Could not open PDF: {str(e)}")
            return

        # Disable button and clear output
        self.btn_process.config(state=tk.DISABLED, text="Processing...")
        self.txt_output.delete(1.0, tk.END)

        try:
            extracted_text = ""
            
            # Process each page (PyMuPDF uses 0-indexed pages)
            for page_num in range(start_page - 1, end_page):
                actual_page_num = page_num + 1
                self.update_progress(f"Processing Page {actual_page_num} of {end_page}...")
                
                # Get the page
                page = pdf_document[page_num]
                
                # Convert page to image (higher resolution for better OCR)
                mat = fitz.Matrix(2.0, 2.0)  # 2x zoom for better quality
                pix = page.get_pixmap(matrix=mat)
                
                # Convert pixmap to PIL Image
                img_data = pix.tobytes("png")
                image = Image.open(io.BytesIO(img_data))
                
                # Perform OCR
                self.update_output(f"\n{'='*60}\n--- Page {actual_page_num} ---\n{'='*60}\n")
                text = pytesseract.image_to_string(image, lang='eng')
                extracted_text += f"\n--- Page {actual_page_num} ---\n{text}\n"
                
                # Update UI progressively
                self.update_output(text + "\n")

            pdf_document.close()
            self.update_progress("")
            messagebox.showinfo("Success", f"OCR Completed Successfully!\nProcessed {end_page - start_page + 1} pages.")

        except Exception as e:
            messagebox.showerror("OCR Error", str(e))
            self.update_progress("Error occurred!")
        finally:
            self.btn_process.config(state=tk.NORMAL, text="Extract Text")

    def update_output(self, text):
        self.txt_output.insert(tk.END, text)
        self.txt_output.see(tk.END)

    def update_progress(self, text):
        self.lbl_progress.config(text=text)

    def save_output(self):
        content = self.txt_output.get(1.0, tk.END)
        if content.strip():
            filename = filedialog.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[("Text files", "*.txt"), ("All files", "*.*")]
            )
            if filename:
                try:
                    with open(filename, 'w', encoding='utf-8') as f:
                        f.write(content)
                    messagebox.showinfo("Success", "File saved successfully!")
                except Exception as e:
                    messagebox.showerror("Error", f"Could not save file: {str(e)}")
        else:
            messagebox.showwarning("Warning", "No content to save!")

if __name__ == "__main__":
    root = tk.Tk()
    app = OCRApp(root)
    root.mainloop()