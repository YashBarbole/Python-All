"""Star Catcher: catch stars and dodge meteors with the arrow keys."""

import random
import tkinter as tk


WIDTH = 640
HEIGHT = 500
PLAYER_Y = 430
PLAYER_STEP = 28


def overlaps(first: tuple[float, ...], second: tuple[float, ...]) -> bool:
    """Return whether two (left, top, right, bottom) boxes overlap."""
    return (
        first[0] < second[2]
        and first[2] > second[0]
        and first[1] < second[3]
        and first[3] > second[1]
    )


class StarCatcher(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Star Catcher")
        self.resizable(False, False)
        self.configure(bg="#080d1b")

        self.canvas = tk.Canvas(
            self,
            width=WIDTH,
            height=HEIGHT,
            bg="#080d1b",
            highlightthickness=0,
        )
        self.canvas.pack()
        self.background: list[int] = []
        self.objects: dict[int, tuple[str, float]] = {}
        self.keys_down: set[str] = set()
        self.score = 0
        self.high_score = 0
        self.lives = 3
        self.frames = 0
        self.running = False

        self._draw_background()
        self.player = self.canvas.create_polygon(
            320,
            PLAYER_Y - 25,
            296,
            PLAYER_Y + 18,
            312,
            PLAYER_Y + 11,
            320,
            PLAYER_Y + 19,
            328,
            PLAYER_Y + 11,
            344,
            PLAYER_Y + 18,
            fill="#38bdf8",
            outline="#e0f2fe",
            width=2,
        )
        self.score_text = self.canvas.create_text(
            22,
            24,
            anchor="w",
            fill="#e2e8f0",
            font=("Segoe UI", 15, "bold"),
        )
        self.lives_text = self.canvas.create_text(
            WIDTH - 22,
            24,
            anchor="e",
            fill="#fb7185",
            font=("Segoe UI", 15, "bold"),
        )
        self.level_text = self.canvas.create_text(
            WIDTH // 2,
            24,
            fill="#a5b4fc",
            font=("Segoe UI", 12, "bold"),
        )
        self.overlay = self.canvas.create_text(
            WIDTH // 2,
            HEIGHT // 2 - 12,
            text="",
            fill="white",
            font=("Segoe UI", 25, "bold"),
            justify="center",
            width=520,
        )
        self.hint = self.canvas.create_text(
            WIDTH // 2,
            HEIGHT // 2 + 74,
            text="",
            fill="#94a3b8",
            font=("Segoe UI", 12),
            justify="center",
            width=520,
        )
        self._show_intro()
        self._update_hud()

        self.bind("<KeyPress>", self._key_press)
        self.bind("<KeyRelease>", self._key_release)
        self.after(30, self._tick)

    def _draw_background(self) -> None:
        for _ in range(70):
            x = random.randint(4, WIDTH - 4)
            y = random.randint(4, HEIGHT - 4)
            size = random.choice((1, 1, 2))
            color = random.choice(("#334155", "#475569", "#64748b"))
            star = self.canvas.create_oval(
                x, y, x + size, y + size, fill=color, outline=""
            )
            self.background.append(star)
        self.canvas.create_rectangle(
            0, 0, WIDTH, 50, fill="#111a2d", outline=""
        )

    def _show_intro(self) -> None:
        self.canvas.itemconfigure(
            self.overlay,
            text="STAR CATCHER",
            fill="#f8fafc",
        )
        self.canvas.itemconfigure(
            self.hint,
            text="Catch the golden stars  +10     Dodge the red meteors\n"
            "Move: ← → or A / D                 Press SPACE to start",
        )

    def _key_press(self, event: tk.Event) -> None:
        key = event.keysym.lower()
        self.keys_down.add(key)
        if key in ("space", "return") and not self.running:
            self._start_game()

    def _key_release(self, event: tk.Event) -> None:
        self.keys_down.discard(event.keysym.lower())

    def _start_game(self) -> None:
        for item in self.objects:
            self.canvas.delete(item)
        self.objects.clear()
        self.score = 0
        self.lives = 3
        self.frames = 0
        self.running = True
        self.canvas.coords(self.player, 320, PLAYER_Y - 25, 296, PLAYER_Y + 18,
                           312, PLAYER_Y + 11, 320, PLAYER_Y + 19,
                           328, PLAYER_Y + 11, 344, PLAYER_Y + 18)
        self.canvas.itemconfigure(self.overlay, text="")
        self.canvas.itemconfigure(self.hint, text="")
        self._update_hud()

    def _tick(self) -> None:
        if self.running:
            self._move_player()
            self._update_objects()
            self._spawn_object()
            self._update_hud()
        self.after(30, self._tick)

    def _move_player(self) -> None:
        bounds = self.canvas.bbox(self.player)
        if bounds is None:
            return
        if self.keys_down.intersection(("left", "a")):
            self.canvas.move(self.player, -PLAYER_STEP, 0)
        if self.keys_down.intersection(("right", "d")):
            self.canvas.move(self.player, PLAYER_STEP, 0)
        bounds = self.canvas.bbox(self.player)
        if bounds is not None:
            if bounds[0] < 8:
                self.canvas.move(self.player, 8 - bounds[0], 0)
            elif bounds[2] > WIDTH - 8:
                self.canvas.move(self.player, WIDTH - 8 - bounds[2], 0)

    def _spawn_object(self) -> None:
        level = self.score // 50 + 1
        spawn_interval = max(7, 24 - 2 * (level - 1))
        if self.frames % spawn_interval == 0:
            kind = random.choices(("star", "meteor"), weights=(0.62, 0.38))[0]
            x = random.randint(20, WIDTH - 20)
            speed = random.uniform(2.5, 3.6) + (level - 1) * 0.35
            if kind == "star":
                item = self.canvas.create_polygon(
                    x, 0, x + 8, 12, x + 19, 14, x + 10, 22,
                    x + 12, 34, x, 28, x - 12, 34, x - 10, 22,
                    x - 19, 14, x - 8, 12,
                    fill="#facc15",
                    outline="#fef08a",
                    width=1,
                )
            else:
                item = self.canvas.create_oval(
                    x - 13,
                    -25,
                    x + 13,
                    1,
                    fill="#f43f5e",
                    outline="#fda4af",
                    width=2,
                )
            self.objects[item] = (kind, speed)
        self.frames += 1

    def _update_objects(self) -> None:
        player_bounds = self.canvas.bbox(self.player)
        if player_bounds is None:
            return
        for item, (kind, speed) in tuple(self.objects.items()):
            self.canvas.move(item, 0, speed)
            bounds = self.canvas.bbox(item)
            if bounds is None:
                self._remove_object(item)
                continue
            if overlaps(player_bounds, bounds):
                self._remove_object(item)
                if kind == "star":
                    self.score += 10
                else:
                    self.lives -= 1
                    if self.lives <= 0:
                        self._game_over()
                        return
            elif bounds[1] > HEIGHT:
                self._remove_object(item)

    def _remove_object(self, item: int) -> None:
        self.canvas.delete(item)
        self.objects.pop(item, None)

    def _update_hud(self) -> None:
        self.canvas.itemconfigure(
            self.score_text,
            text=f"SCORE  {self.score}    BEST  {self.high_score}",
        )
        self.canvas.itemconfigure(self.lives_text, text=f"LIVES  {self.lives}")
        self.canvas.itemconfigure(
            self.level_text,
            text=f"LEVEL  {self.score // 50 + 1}",
        )

    def _game_over(self) -> None:
        self.running = False
        self.high_score = max(self.high_score, self.score)
        self._update_hud()
        self.canvas.itemconfigure(
            self.overlay,
            text=f"GAME OVER\nScore: {self.score}",
            fill="#fda4af",
        )
        self.canvas.itemconfigure(
            self.hint,
            text="Press SPACE or ENTER to play again",
        )


if __name__ == "__main__":
    StarCatcher().mainloop()
