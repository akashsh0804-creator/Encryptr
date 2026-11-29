import customtkinter as ctk
from database.db_operations import get_recent_operations


class HistoryView(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color="transparent", corner_radius=20)
        self.pack(fill="both", expand=True, padx=20, pady=20)

        title = ctk.CTkLabel(
            self,
            text="ENCRYPTION & FILE HISTORY",
            font=("Arial", 24, "bold"),
            text_color="#69433A"
        )
        title.pack(pady=(5, 12))

        ctk.CTkButton(
            self,
            text="Refresh history",
            command=self.refresh,
            fg_color="#679499",
            hover_color="#47777c",
            text_color="#212529"
        ).pack(pady=(0, 10))

        self.output = ctk.CTkTextbox(
            self,
            fg_color="#EDE0D4",
            text_color="#69433A",
            border_width=2,
            border_color="#5C5C5C",
            font=("Consolas", 12)
        )
        self.output.pack(fill="both", expand=True)
        self.refresh()

    def refresh(self):
        self.output.delete("1.0", "end")
        try:
            rows = get_recent_operations(100)
            if not rows:
                self.output.insert("end", "No encryption or file operations have been recorded yet.")
                return
            for row in rows:
                created = row["created_at"]
                self.output.insert(
                    "end",
                    f'#{row["id"]}  {created}  {row["operation"]}  '
                    f'{row["status"]}\n'
                    f'    File: {row["file_name"]}\n'
                    f'    Algorithm: {row["algorithm"]} | '
                    f'Input: {row["input_size"]} bytes | '
                    f'Output: {row["output_size"]} bytes\n\n'
                )
        except Exception as exc:
            self.output.insert(
                "end",
                "Could not load MySQL history.\n\n"
                "Check that MySQL Server is running, the encryptr database "
                "exists, and the ENCRYPTR_DB_* environment variables are set.\n\n"
                f"Details: {exc}"
            )
