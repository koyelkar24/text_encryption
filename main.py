import tkinter as tk
from tkinter import messagebox
import crypto_utils as crypto


BG_DARK = "#0a0f0d"        
BG_PANEL = "#111a16"       
NEON_GREEN = "#39ff14"     
TEXT_MUTED = "#88a096"     
WHITE = "#ffffff"

class RansomwareSimApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Text Encryption Utility")
        self.root.geometry("450x480") 
        self.root.resizable(False, False)
        
        self.setup_styles()
        self.build_ui()
        
    def setup_styles(self):
        self.title_font = ("Consolas", 22, "bold")
        self.label_font = ("Consolas", 11, "bold")
        self.input_font = ("Consolas", 12)
        self.btn_font = ("Consolas", 12, "bold")

    def build_ui(self):
        
        accent_bar = tk.Frame(self.root, bg=NEON_GREEN, height=4)
        accent_bar.pack(fill=tk.X)

        main_container = tk.Frame(self.root, bg=BG_DARK, padx=20, pady=20)
        main_container.pack(fill=tk.BOTH, expand=True)

        
        title_label = tk.Label(
            main_container, text="TEXT ENCRYPTION", 
            fg=NEON_GREEN, bg=BG_DARK, font=self.title_font
        )
        title_label.pack(anchor=tk.W, pady=(5, 20))

        
        panel = tk.Frame(
            main_container, bg=BG_PANEL, 
            highlightbackground=NEON_GREEN, highlightthickness=1, bd=0
        )
        panel.pack(fill=tk.BOTH, expand=True)
        
        inner_panel = tk.Frame(panel, bg=BG_PANEL, padx=15, pady=15)
        inner_panel.pack(fill=tk.BOTH, expand=True)

        tk.Label(
            inner_panel, text="Enter Text Payload Directly:", 
            fg=NEON_GREEN, bg=BG_PANEL, font=self.label_font
        ).pack(anchor=tk.W)
        
        self.text_input = tk.Text(
            inner_panel, height=6, bg=BG_DARK, fg=WHITE, 
            insertbackground=NEON_GREEN, bd=1, relief=tk.SOLID, font=self.input_font
        )
        self.text_input.pack(fill=tk.X, pady=(5, 15))

        
        key_label_frame = tk.Frame(inner_panel, bg=BG_PANEL)
        key_label_frame.pack(fill=tk.X)
        
        tk.Label(
            key_label_frame, text="Enter Secret Key:", 
            fg=NEON_GREEN, bg=BG_PANEL, font=self.label_font
        ).pack(side=tk.LEFT)
        
        self.hide_key = tk.BooleanVar(value=True)
        self.eye_btn = tk.Button(
            key_label_frame, text="👁", bg=BG_PANEL, fg=NEON_GREEN, bd=0, 
            activebackground=BG_PANEL, command=self.toggle_key_visibility, cursor="hand2"
        )
        self.eye_btn.pack(side=tk.RIGHT)

        self.key_entry = tk.Entry(
            inner_panel, bg=BG_DARK, fg=WHITE, show="*",
            insertbackground=NEON_GREEN, bd=1, relief=tk.SOLID, font=self.input_font
        )
        self.key_entry.pack(fill=tk.X, pady=(5, 20))

        
        self.btn_encrypt = tk.Button(
            inner_panel, text="Encrypt Selection", bg=BG_DARK, fg=NEON_GREEN,
            activebackground=NEON_GREEN, activeforeground=BG_DARK,
            bd=1, relief=tk.SOLID, font=self.btn_font, cursor="hand2", pady=8,
            command=self.handle_encryption
        )
        self.btn_encrypt.pack(fill=tk.X, pady=(0, 10))

        self.btn_decrypt = tk.Button(
            inner_panel, text="Decrypt Selection", bg=BG_DARK, fg=NEON_GREEN,
            activebackground=NEON_GREEN, activeforeground=BG_DARK,
            bd=1, relief=tk.SOLID, font=self.btn_font, cursor="hand2", pady=8,
            command=self.handle_decryption
        )
        self.btn_decrypt.pack(fill=tk.X)

    def toggle_key_visibility(self):
        if self.hide_key.get():
            self.key_entry.config(show="")
            self.hide_key.set(False)
        else:
            self.key_entry.config(show="*")
            self.hide_key.set(True)

    def create_result_window(self, header_text, content_text, header_bg):
        popup = tk.Toplevel(self.root)
        popup.title(header_text.lower())
        popup.geometry("380x220")
        popup.configure(bg=BG_DARK)
        
        header = tk.Label(
            popup, text=header_text, bg=header_bg, fg=WHITE, 
            font=("Consolas", 14, "bold"), anchor=tk.W, padx=10, pady=6
        )
        header.pack(fill=tk.X)
        
        text_frame = tk.Frame(popup, bg=BG_DARK, padx=10, pady=10)
        text_frame.pack(fill=tk.BOTH, expand=True)
        
        display_box = tk.Text(
            text_frame, bg=BG_DARK, fg=WHITE, font=self.input_font,
            bd=1, relief=tk.SOLID, insertbackground=NEON_GREEN
        )
        display_box.pack(fill=tk.BOTH, expand=True)
        display_box.insert(tk.END, content_text)
        display_box.config(state=tk.DISABLED)

    def handle_encryption(self):
        text_data = self.text_input.get("1.0", tk.END).strip()
        secret_key = self.key_entry.get().strip()
        
        if not text_data:
            messagebox.showwarning("Missing Data", "Please input text to encrypt.")
            return
            
        encrypted_result = crypto.encrypt_text(text_data, secret_key)
        self.create_result_window("ENCRYPT", encrypted_result, "#d32f2f")

    def handle_decryption(self):
        text_data = self.text_input.get("1.0", tk.END).strip()
        secret_key = self.key_entry.get().strip()
        
        if not text_data:
            messagebox.showwarning("Missing Data", "Please input text to decrypt.")
            return
            
        decrypted_result = crypto.decrypt_text(text_data, secret_key)
        
        bar_color = "#d32f2f" if "ERROR:" in decrypted_result else "#2e7d32"
        self.create_result_window("DECRYPT", decrypted_result, bar_color)

if __name__ == "__main__":
    root = tk.Tk()
    app = RansomwareSimApp(root)
    root.mainloop()