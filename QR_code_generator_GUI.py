import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import qrcode
from PIL import Image, ImageTk
import os

class QRCodeGeneratorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("QR Code Generator")
        self.root.geometry("600x700")
        self.root.resizable(False, False)
        
        # Variables
        self.url_var = tk.StringVar()
        self.qr_color_var = tk.StringVar(value="black")
        self.bg_color_var = tk.StringVar(value="white")
        self.qr_image = None
        self.qr_photo = None
        
        # Create UI
        self.create_widgets()
        
    def create_widgets(self):
        # Title
        title_label = tk.Label(
            self.root,
            text="QR Code Generator",
            font=('Arial', 24, 'bold'),
            pady=20
        )
        title_label.pack()
        
        # Input Frame
        input_frame = ttk.LabelFrame(self.root, text="Enter Details", padding="20")
        input_frame.pack(padx=20, pady=10, fill="x")
        
        # URL Input
        url_label = ttk.Label(input_frame, text="Website URL:", font=('Arial', 11))
        url_label.grid(row=0, column=0, sticky="w", pady=5)
        
        url_entry = ttk.Entry(input_frame, textvariable=self.url_var, width=50, font=('Arial', 10))
        url_entry.grid(row=1, column=0, columnspan=2, pady=5, sticky="ew")
        url_entry.insert(0, "https://www.example.com")
        
        # Color Selection Frame
        color_frame = ttk.Frame(input_frame)
        color_frame.grid(row=2, column=0, columnspan=2, pady=10)
        
        # QR Code Color
        ttk.Label(color_frame, text="QR Color:", font=('Arial', 10)).grid(row=0, column=0, padx=5, sticky="w")
        qr_color_combo = ttk.Combobox(
            color_frame, 
            textvariable=self.qr_color_var,
            values=["black", "red", "blue", "green", "purple", "orange", "brown", "navy"],
            state="readonly",
            width=15
        )
        qr_color_combo.grid(row=0, column=1, padx=5)
        
        # Background Color
        ttk.Label(color_frame, text="Background:", font=('Arial', 10)).grid(row=0, column=2, padx=5, sticky="w")
        bg_color_combo = ttk.Combobox(
            color_frame,
            textvariable=self.bg_color_var,
            values=["white", "lightgray", "lightyellow", "lightblue", "lightgreen", "lightpink"],
            state="readonly",
            width=15
        )
        bg_color_combo.grid(row=0, column=3, padx=5)
        
        # Buttons Frame
        button_frame = ttk.Frame(input_frame)
        button_frame.grid(row=3, column=0, columnspan=2, pady=15)
        
        # Generate Button
        generate_btn = tk.Button(
            button_frame,
            text="Generate QR Code",
            command=self.generate_qr,
            bg="#4CAF50",
            fg="white",
            font=('Arial', 12, 'bold'),
            padx=20,
            pady=10,
            cursor="hand2"
        )
        generate_btn.pack(side="left", padx=10)
        
        # Save Button
        self.save_btn = tk.Button(
            button_frame,
            text="Save QR Code",
            command=self.save_qr,
            bg="#2196F3",
            fg="white",
            font=('Arial', 12, 'bold'),
            padx=20,
            pady=10,
            cursor="hand2",
            state="disabled"
        )
        self.save_btn.pack(side="left", padx=10)
        
        # Preview Frame
        preview_frame = ttk.LabelFrame(self.root, text="QR Code Preview", padding="20")
        preview_frame.pack(padx=20, pady=10, fill="both", expand=True)
        
        # QR Code Display
        self.qr_display = tk.Label(
            preview_frame,
            text="Enter a URL and click 'Generate QR Code'",
            font=('Arial', 12),
            bg="#f0f0f0",
            width=40,
            height=15
        )
        self.qr_display.pack()
        
        # Info Label
        info_label = tk.Label(
            self.root,
            text="Scan the QR code with any smartphone camera",
            font=('Arial', 9, 'italic'),
            fg="gray"
        )
        info_label.pack(pady=10)
        
    def generate_qr(self):
        url = self.url_var.get().strip()
        
        if not url:
            messagebox.showerror("Error", "Please enter a URL!")
            return
        
        try:
            # Create QR code
            qr = qrcode.QRCode(
                version=1,
                error_correction=qrcode.constants.ERROR_CORRECT_L,
                box_size=10,
                border=4,
            )
            
            qr.add_data(url)
            qr.make(fit=True)
            
            # Create image
            self.qr_image = qr.make_image(
                fill_color=self.qr_color_var.get(),
                back_color=self.bg_color_var.get()
            )
            
            # Resize for display (use LANCZOS or ANTIALIAS for compatibility)
            display_size = (300, 300)
            try:
                qr_display = self.qr_image.resize(display_size, Image.LANCZOS)
            except AttributeError:
                qr_display = self.qr_image.resize(display_size, Image.ANTIALIAS)
            
            # Convert to PhotoImage
            self.qr_photo = ImageTk.PhotoImage(qr_display)
            
            # Update display
            self.qr_display.config(image=self.qr_photo, text="", bg="white")
            self.qr_display.image = self.qr_photo
            
            # Enable save button
            self.save_btn.config(state="normal")
            
            # Show success message without blocking
            self.root.update()
            messagebox.showinfo("Success", "QR Code generated successfully!\nPreview is displayed below.")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate QR code: {str(e)}")
    
    def save_qr(self):
        if not self.qr_image:
            messagebox.showerror("Error", "Please generate a QR code first!")
            return
        
        try:
            # Open save dialog
            file_path = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[
                    ("PNG files", "*.png"),
                    ("JPEG files", "*.jpg"),
                    ("All files", "*.*")
                ],
                initialfile="qrcode.png"
            )
            
            if file_path:
                # Save the QR code
                self.qr_image.save(file_path)
                messagebox.showinfo("Success", f"QR Code saved successfully!\n\nLocation: {file_path}")
        
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save QR code: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = QRCodeGeneratorGUI(root)
    root.mainloop()
