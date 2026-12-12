import customtkinter as ctk
import threading
import queue

from assistant import process_command
from database import (
    initialize_database,
    save_history,
    get_history,
    clear_history
)

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class VirtualAssistant(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("AI Virtual Assistant | Urvish Patel")
        self.geometry("1100x700")
        self.minsize(800, 550)

        initialize_database()

        self.results = queue.Queue()
        self.busy = False

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.create_sidebar()
        self.create_main_area()

        self.add_message(
            "Assistant",
            "Hello Sir! Welcome to your AI Virtual Assistant."
        )

        self.after(100, self.check_results)

    def create_sidebar(self):

        sidebar = ctk.CTkFrame(
            self,
            width=220,
            corner_radius=0
        )
        sidebar.grid(row=0, column=0, sticky="nsew")
        sidebar.grid_propagate(False)

        ctk.CTkLabel(
            sidebar,
            text="🤖",
            font=("Segoe UI Emoji", 48)
        ).pack(pady=(25, 5))

        ctk.CTkLabel(
            sidebar,
            text="AI ASSISTANT",
            font=("Arial", 20, "bold")
        ).pack(pady=10)

        buttons = [
            ("Weather", "weather in Ahmedabad"),
            ("Latest News", "latest news"),
            ("Wikipedia", "wikipedia "),
            ("Reminders", "remind me in "),
            ("Set Alarm", "set alarm at "),
            ("File Search", "find "),
            ("Volume Control", "volume "),
            ("Open Google", "open google"),
            ("Help", "help")
        ]

        for label, command in buttons:
            ctk.CTkButton(
                sidebar,
                text=label,
                height=35,
                command=lambda c=command: self.quick_command(c)
            ).pack(fill="x", padx=15, pady=4)

        ctk.CTkButton(
            sidebar,
            text="Chat History",
            command=self.show_history
        ).pack(fill="x", padx=15, pady=4)

        ctk.CTkButton(
            sidebar,
            text="Clear History",
            fg_color="#b91c1c",
            hover_color="#991b1b",
            command=self.clear_chat
        ).pack(fill="x", padx=15, pady=4)

        ctk.CTkLabel(
            sidebar,
            text="Developed by\nUrvish Patel",
            text_color="gray",
            font=("Arial", 12)
        ).pack(side="bottom", pady=15)

    def create_main_area(self):

        main = ctk.CTkFrame(self, fg_color="transparent")
        main.grid(row=0, column=1, sticky="nsew", padx=20, pady=20)

        main.grid_columnconfigure(0, weight=1)
        main.grid_rowconfigure(2, weight=1)

        ctk.CTkLabel(
            main,
            text="Your Personal Virtual Assistant",
            font=("Arial", 26, "bold")
        ).grid(row=0, column=0, sticky="w", pady=(0, 8))

        self.status = ctk.CTkLabel(
            main,
            text="● Ready to help",
            text_color="#22c55e"
        )
        self.status.grid(row=1, column=0, sticky="w")

        self.chat = ctk.CTkTextbox(
            main,
            font=("Arial", 15),
            corner_radius=12,
            wrap="word"
        )
        self.chat.grid(
            row=2,
            column=0,
            sticky="nsew",
            pady=15
        )

        self.chat.configure(state="disabled")

        bottom = ctk.CTkFrame(main, fg_color="transparent")
        bottom.grid(row=3, column=0, sticky="ew")
        bottom.grid_columnconfigure(0, weight=1)

        self.entry = ctk.CTkEntry(
            bottom,
            placeholder_text="Type your command here...",
            height=48,
            font=("Arial", 15)
        )
        self.entry.grid(row=0, column=0, sticky="ew", padx=(0, 10))
        self.entry.bind("<Return>", lambda event: self.send_message())

        self.send_button = ctk.CTkButton(
            bottom,
            text="Send",
            width=100,
            height=48,
            command=self.send_message
        )
        self.send_button.grid(row=0, column=1)

    def add_message(self, sender, message):

        self.chat.configure(state="normal")

        self.chat.insert(
            "end",
            f"\n{sender}:\n{message}\n"
        )

        self.chat.see("end")
        self.chat.configure(state="disabled")

    def send_message(self):

        if self.busy:
            return

        command = self.entry.get().strip()

        if not command:
            return

        self.entry.delete(0, "end")
        self.add_message("You", command)

        self.busy = True
        self.send_button.configure(state="disabled")
        self.status.configure(
            text="● Processing...",
            text_color="#f59e0b"
        )

        threading.Thread(
            target=self.run_command,
            args=(command,),
            daemon=True
        ).start()

    def run_command(self, command):

        try:
            response = process_command(command)
            save_history(command, response)

        except Exception as e:
            response = f"Error: {e}"

        self.results.put(response)

    def check_results(self):

        try:
            while True:
                response = self.results.get_nowait()

                self.add_message("Assistant", response)

                self.busy = False
                self.send_button.configure(state="normal")
                self.status.configure(
                    text="● Ready to help",
                    text_color="#22c55e"
                )

        except queue.Empty:
            pass

        self.after(100, self.check_results)

    def quick_command(self, command):

        self.entry.delete(0, "end")
        self.entry.insert(0, command)
        self.entry.focus()

        if not command.endswith(" "):
            self.send_message()

    def show_history(self):

        window = ctk.CTkToplevel(self)
        window.title("Chat History")
        window.geometry("650x500")

        textbox = ctk.CTkTextbox(window, font=("Arial", 14))
        textbox.pack(fill="both", expand=True, padx=15, pady=15)

        for command, response in get_history():
            textbox.insert(
                "end",
                f"You: {command}\nAssistant: {response}\n\n"
            )

        textbox.configure(state="disabled")

    def clear_chat(self):

        if self.busy:
            return

        clear_history()

        self.chat.configure(state="normal")
        self.chat.delete("1.0", "end")
        self.chat.configure(state="disabled")

        self.add_message("Assistant", "Chat history cleared.")


if __name__ == "__main__":
    app = VirtualAssistant()
    app.mainloop()