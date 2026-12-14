"""A small Rock, Paper, Scissors game built with Tkinter."""

import random
import tkinter as tk


CHOICES = ("Rock", "Paper", "Scissors")


def determine_winner(player_choice: str, computer_choice: str) -> str:
    """Return 'player', 'computer', or 'draw' for a round."""
    if player_choice not in CHOICES or computer_choice not in CHOICES:
        raise ValueError("Choices must be Rock, Paper, or Scissors.")
    if player_choice == computer_choice:
        return "draw"
    if (player_choice, computer_choice) in (
        ("Rock", "Scissors"),
        ("Paper", "Rock"),
        ("Scissors", "Paper"),
    ):
        return "player"
    return "computer"


class RockPaperScissorsApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Rock, Paper, Scissors")
        self.geometry("440x440")
        self.resizable(False, False)
        self.configure(bg="#18212f")

        self.player_score = 0
        self.computer_score = 0
        self.score_label = tk.Label(
            self,
            text="You  0  -  0  Computer",
            font=("Segoe UI", 16, "bold"),
            bg="#18212f",
            fg="#f3f4f6",
        )
        self.score_label.pack(pady=(28, 24))

        tk.Label(
            self,
            text="Choose your move",
            font=("Segoe UI", 13),
            bg="#18212f",
            fg="#cbd5e1",
        ).pack(pady=(0, 14))

        choices_frame = tk.Frame(self, bg="#18212f")
        choices_frame.pack()
        for choice in CHOICES:
            tk.Button(
                choices_frame,
                text=choice,
                command=lambda selected=choice: self.play(selected),
                font=("Segoe UI", 11, "bold"),
                bg="#3b82f6",
                fg="white",
                activebackground="#2563eb",
                activeforeground="white",
                relief="flat",
                padx=12,
                pady=10,
                cursor="hand2",
            ).pack(side="left", padx=5)

        self.moves_label = tk.Label(
            self,
            text="You: -     Computer: -",
            font=("Segoe UI", 12),
            bg="#18212f",
            fg="#cbd5e1",
        )
        self.moves_label.pack(pady=(30, 10))

        self.result_label = tk.Label(
            self,
            text="First to play wins the round!",
            font=("Segoe UI", 17, "bold"),
            bg="#18212f",
            fg="#fbbf24",
            wraplength=380,
        )
        self.result_label.pack(pady=10)

        tk.Button(
            self,
            text="Reset score",
            command=self.reset_score,
            font=("Segoe UI", 10),
            bg="#334155",
            fg="#f3f4f6",
            activebackground="#475569",
            activeforeground="white",
            relief="flat",
            padx=14,
            pady=8,
            cursor="hand2",
        ).pack(pady=(24, 0))

    def play(self, player_choice: str) -> None:
        computer_choice = random.choice(CHOICES)
        outcome = determine_winner(player_choice, computer_choice)
        self.moves_label.config(
            text=f"You: {player_choice}     Computer: {computer_choice}"
        )

        if outcome == "player":
            self.player_score += 1
            self.result_label.config(text="You win this round!", fg="#4ade80")
        elif outcome == "computer":
            self.computer_score += 1
            self.result_label.config(text="Computer wins this round!", fg="#fb7185")
        else:
            self.result_label.config(text="It's a draw!", fg="#fbbf24")

        self.score_label.config(
            text=f"You  {self.player_score}  -  {self.computer_score}  Computer"
        )

    def reset_score(self) -> None:
        self.player_score = 0
        self.computer_score = 0
        self.score_label.config(text="You  0  -  0  Computer")
        self.moves_label.config(text="You: -     Computer: -")
        self.result_label.config(text="First to play wins the round!", fg="#fbbf24")


if __name__ == "__main__":
    RockPaperScissorsApp().mainloop()
