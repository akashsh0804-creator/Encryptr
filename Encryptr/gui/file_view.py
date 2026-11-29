import os
import customtkinter as ctk
from tkinter import filedialog
from services.file_crypto import encrypt_file, decrypt_file
from database.db_operations import add_file_operation


class FileView(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent", corner_radius=20)
        self.pack(fill="both", expand=True, padx=20, pady=20)
        self.input_path = None

        #__________FILE LOCATION__________
        self.file_label = ctk.CTkLabel(
            self,
            text="No file selected",
            text_color="#69433A",
            font=("Arial", 20),
            wraplength=650
        )
        self.file_label.place(
            relx=0,
            rely=0.28,
            anchor="w"
        )

        #__________Input Box__________
        self.pass_inputbox = ctk.CTkEntry(
            self,
            show="*",
            corner_radius=8,
            fg_color="#EDE0D4",
            text_color="#69433A",
            font=("Arial",20),
            placeholder_text="Enter your password here...",
            placeholder_text_color="#888888"
        )
        self.pass_inputbox.place(
            relx=0.33,
            rely=0.47,
            anchor="center",
            relwidth=0.65,
            relheight=0.13
        )

        #__________Buttons__________
        self.encrypt = ctk.CTkButton(
            self,
            corner_radius=8,
            fg_color="#38b000",
            hover_color="#007200",
            text="Encrypt file",
            text_color="#212529",
            font=("Arial", 13),
            command=self.encrypt_action
        ).place(
            relx=1,
            rely=0.08,
            anchor="e",
            relwidth=0.33,
            relheight=0.13
        )
        
        self.decrypt = ctk.CTkButton(
            self,
            corner_radius=8,
            fg_color="#ED254E",
            hover_color="#9B2226",
            text="Decrypt .enc file",
            text_color="#212529",
            font=("Arial", 13),
            command=self.decrypt_action
        ).place(
            relx=1,
            rely=0.28,
            anchor="e",
            relwidth=0.33,
            relheight=0.13
        )

        self.file_select = ctk.CTkButton(
            self,
            text="Choose your file",
            corner_radius=8,
            fg_color="#00b4d8",
            hover_color="#07beb8",
            text_color="#212529",
            font=("Arial", 18),
            command=self.choose_file
        ).place(
            relx=0,
            rely=0.08,
            anchor="w",
            relwidth=0.33,
            relheight=0.13
        )

        #__________Algo. Selection__________
        self.algorithm = ctk.CTkSegmentedButton(
            self,
            values=["AES", "ChaCha20"],
            corner_radius=8,
            fg_color="#679499",
            selected_color="#00b4d8",
            selected_hover_color="#07beb8",
            unselected_color="#80ced7",
            unselected_hover_color="#3dccc7",
            text_color="#212529",
            font=("Arial", 13)
        )
        self.algorithm.place(
            relx=1,
            rely=0.47,
            anchor="e",
            relwidth=0.33,
            relheight=0.13
        )
        self.algorithm.set("AES")

        #__________Output Box__________
        self.outputbox = ctk.CTkTextbox(
            self,
            corner_radius=8,
            fg_color="#EDE0D4",
            text_color="#69433A",
            border_width=2,
            border_color="#5C5C5C",
            font=("Arial", 14),
            state="disabled"
        )
        self.outputbox.place(
            relx=0.5,
            rely=0.8,
            anchor="center",
            relwidth=1,
            relheight=0.4
        )
        self.set_output(
            "Select a file and enter a password."
        )

    #--------------------------------------------------------------------------------------------------------------
    #__________Encryption__________
    def encrypt_action(self):
        if not self.input_path:
            self.set_output("Please select a file first.")
            return
        password = self.pass_inputbox.get()
        if not password:
            self.set_output("Please enter a password.")
            return

        source_name = os.path.basename(self.input_path)
        output_path = filedialog.asksaveasfilename(
            title="Save encrypted file",
            initialfile=source_name + ".enc",
            defaultextension=".enc",
            filetypes=[("Encryptr encrypted file", "*.enc"), ("All files", "*.*")]
        )
        if not output_path:
            return

        algorithm = self.algorithm.get()
        try:
            input_size, output_size = encrypt_file(
                self.input_path, output_path, password, algorithm
            )
            db_error = self._record(
                "ENCRYPT", source_name, algorithm, "SUCCESS",
                input_size, output_size
            )
            message = (
                f"Encryption successful.\n\nAlgorithm: {algorithm}-256-GCM"
                if algorithm == "AES" else
                f"Encryption successful.\n\nAlgorithm: ChaCha20-Poly1305"
            )
            message += f"\nOriginal size: {input_size:,} bytes"
            message += f"\nEncrypted size: {output_size:,} bytes"
            message += f"\nSaved to: {output_path}"
            if db_error:
                message += "\n\nDatabase history could not be saved. Check MySQL settings."
            self.set_output(message)
        except Exception as exc:
            db_error = self._record("ENCRYPT", source_name, algorithm, "FAILED")
            self.set_output(f"Encryption failed:\n{exc}")

    #__________Decryption__________
    def decrypt_action(self):
        if not self.input_path:
            self.set_output("Please select an .enc file first.")
            return
        password = self.pass_inputbox.get()
        if not password:
            self.set_output("Please enter the password used for encryption.")
            return
        if not self.input_path.lower().endswith(".enc"):
            self.set_output("Please choose an Encryptr .enc file.")
            return

        suggested = os.path.basename(self.input_path)[:-4]
        output_path = filedialog.asksaveasfilename(
            title="Save decrypted file",
            initialfile=suggested or "decrypted_file",
            filetypes=[("All files", "*.*")]
        )
        if not output_path:
            return

        source_name = os.path.basename(self.input_path)
        try:
            input_size, output_size, algorithm = decrypt_file(
                self.input_path, output_path, password
            )
            db_error = self._record(
                "DECRYPT", source_name, algorithm, "SUCCESS",
                input_size, output_size
            )
            message = (
                f"Decryption successful.\n\nAlgorithm: {algorithm}"
                f"\nEncrypted size: {input_size:,} bytes"
                f"\nRestored size: {output_size:,} bytes"
                f"\nSaved to: {output_path}"
            )
            if db_error:
                message += "\n\nDatabase history could not be saved. Check MySQL settings."
            self.set_output(message)
        except Exception as exc:
            self._record("DECRYPT", source_name, "UNKNOWN", "FAILED")
            self.set_output(f"Decryption failed:\n{exc}")

    #--------------------------------------------------------------------------------------------------------------
    #__________File Selection and Data Recording__________
    def choose_file(self):
        path = filedialog.askopenfilename(
            title="Select a file",
            filetypes=[
                ("Supported documents and Encryptr files",
                 "*.txt *.docx *.pdf *.enc"),
                ("All files", "*.*"),
            ],
        )
        if path:
            self.input_path = path
            self.file_label.configure(text=path)

    def _record(self, operation, name, algorithm, status, in_size=None, out_size=None):
        try:
            add_file_operation(operation, name, algorithm, status, in_size, out_size)
            return None
        except Exception as exc:
            return str(exc)
        
    #--------------------------------------------------------------------------------------------------------------
    #__________Setting Output__________
    def set_output(self, message):
        self.outputbox.configure(state="normal")
        self.outputbox.delete("1.0", "end")
        self.outputbox.insert("1.0", message)
        self.outputbox.configure(state="disabled")
