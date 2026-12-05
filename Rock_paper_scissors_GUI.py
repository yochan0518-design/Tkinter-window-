# ROCK PAPER SCISSORS GUI for kid based game 
import random
import tkinter as tk


class KidsRockPaperScissorsApp:
    CHOICES = {
        "Rock": {"emoji": "🪨", "color": "#FFADAD"},
        "Paper": {"emoji": "📄", "color": "#FDFFB6"},
        "Scissors": {"emoji": "✂️", "color": "#9BF6FF"},
    }
    WINNING_PAIRS = {
        ("Rock", "Scissors"),
        ("Paper", "Rock"),
        ("Scissors", "Paper"),
    }

    BG_COLOR = "#FFF8E7"
    CARD_BG = "#FFFFFF"
    TITLE_COLOR = "#FF595E"
    FONT_FAMILY = "Comic Sans MS"

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Rock, Paper, Scissors!")
        self.root.geometry("460x430")
        self.root.resizable(False, False)
        self.root.configure(bg=self.BG_COLOR)

        self.player_score = 0
        self.computer_score = 0
        self.ties = 0

        self._build_ui()

    def _build_ui(self) -> None:
        title_label = tk.Label(
            self.root,
            text="🌟 Rock, Paper, Scissors! 🌟",
            font=(self.FONT_FAMILY, 19, "bold"),
            bg=self.BG_COLOR,
            fg=self.TITLE_COLOR,
        )
        title_label.pack(pady=(15, 6))

        self.score_label = tk.Label(
            self.root,
            text="⭐ You: 0   |   🤖 Robo: 0   |   🤝 Ties: 0",
            font=(self.FONT_FAMILY, 11, "bold"),
            bg="#CAFFBF",
            fg="#2B2D42",
            padx=14,
            pady=6,
        )
        self.score_label.pack(pady=5)

        arena_frame = tk.Frame(self.root, bg=self.CARD_BG, padx=20, pady=12)
        arena_frame.pack(pady=14)

        self.player_pick_label = tk.Label(
            arena_frame,
            text="❓\nYou",
            font=(self.FONT_FAMILY, 15, "bold"),
            bg=self.CARD_BG,
            fg="#1982C4",
            width=7,
        )
        self.player_pick_label.pack(side=tk.LEFT, padx=8)

        vs_label = tk.Label(
            arena_frame,
            text="VS",
            font=(self.FONT_FAMILY, 14, "bold"),
            bg=self.CARD_BG,
            fg="#FF924C",
        )
        vs_label.pack(side=tk.LEFT, padx=5)

        self.robo_pick_label = tk.Label(
            arena_frame,
            text="❓\nRobo",
            font=(self.FONT_FAMILY, 15, "bold"),
            bg=self.CARD_BG,
            fg="#6A4C93",
            width=7,
        )
        self.robo_pick_label.pack(side=tk.LEFT, padx=8)

        self.result_label = tk.Label(
            self.root,
            text="Pick a move below to play! 👇",
            font=(self.FONT_FAMILY, 14, "bold"),
            bg=self.BG_COLOR,
            fg="#3A86FF",
        )
        self.result_label.pack(pady=(4, 10))

        choices_frame = tk.Frame(self.root, bg=self.BG_COLOR)
        choices_frame.pack(pady=4)

        for choice, details in self.CHOICES.items():
            btn = tk.Button(
                choices_frame,
                text=f"{details['emoji']}\n{choice}",
                font=(self.FONT_FAMILY, 12, "bold"),
                bg=details["color"],
                activebackground="#BDB2FF",
                fg="#2B2D42",
                width=8,
                height=2,
                relief=tk.FLAT,
                bd=0,
                cursor="hand2",
                command=lambda c=choice: self.play_round(c),
            )
            btn.pack(side=tk.LEFT, padx=8)

        reset_button = tk.Button(
            self.root,
            text="🔄 Reset Score",
            font=(self.FONT_FAMILY, 10, "bold"),
            bg="#FFD6A5",
            activebackground="#FFADAD",
            fg="#2B2D42",
            relief=tk.FLAT,
            bd=0,
            padx=12,
            pady=5,
            cursor="hand2",
            command=self.reset_game,
        )
        reset_button.pack(pady=(16, 10))

    def play_round(self, player_choice: str) -> None:
        robo_choice = random.choice(list(self.CHOICES.keys()))

        self.player_pick_label.config(
            text=f"{self.CHOICES[player_choice]['emoji']}\nYou"
        )
        self.robo_pick_label.config(
            text=f"{self.CHOICES[robo_choice]['emoji']}\nRobo"
        )

        if player_choice == robo_choice:
            self.ties += 1
            self.result_label.config(text="🙈 It's a Tie!", fg="#FF924C")
        elif (player_choice, robo_choice) in self.WINNING_PAIRS:
            self.player_score += 1
            self.result_label.config(text="🎉 You Beat Robo! 🏆", fg="#2EC4B6")
        else:
            self.computer_score += 1
            self.result_label.config(text="🤖 Robo Wins! 🎈", fg="#FF595E")

        self._update_score_label()

    def reset_game(self) -> None:
        self.player_score = 0
        self.computer_score = 0
        self.ties = 0
        self.player_pick_label.config(text="❓\nYou")
        self.robo_pick_label.config(text="❓\nRobo")
        self.result_label.config(text="Pick a move below to play! 👇", fg="#3A86FF")
        self._update_score_label()

    def _update_score_label(self) -> None:
        self.score_label.config(
            text=f"⭐ You: {self.player_score}   |   🤖 Robo: {self.computer_score}   |   🤝 Ties: {self.ties}"
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = KidsRockPaperScissorsApp(root)
    root.mainloop()

