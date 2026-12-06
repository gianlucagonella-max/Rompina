#!/usr/bin/env python3
"""Fullscreen Italian surprise app — Mac-friendly (tkinter)."""

from __future__ import annotations

import tkinter as tk

BUTTON_LABEL = "CLICCA QUI"
LOVE_PHRASE = "TI AMO, DAL TUO ROMPINO"
HEARTS = "♥  ❤️  ♥  ❤️  ♥"

BG = "#1a0a10"
ROSE = "#ff4d6d"
CREAM = "#fff5f7"
HEART = "#ff2d55"


class LoveApp:
    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title("CLICCA QUI")
        self.root.configure(bg=BG)
        self.root.attributes("-fullscreen", True)
        self.root.bind("<Escape>", self._exit_fullscreen)
        self.root.bind("<Command-q>", lambda _e: self.root.destroy())
        self.root.bind("<Command-w>", lambda _e: self.root.destroy())

        self.container = tk.Frame(self.root, bg=BG)
        self.container.place(relx=0.5, rely=0.5, anchor="center")

        self.btn = tk.Button(
            self.container,
            text=BUTTON_LABEL,
            font=("Avenir Next", 36, "bold"),
            fg=CREAM,
            bg=ROSE,
            activeforeground=CREAM,
            activebackground="#c9184a",
            relief="flat",
            bd=0,
            padx=40,
            pady=22,
            cursor="hand2",
            command=self._on_click,
        )
        self.btn.pack()

        self.phrase = tk.Label(
            self.container,
            text=LOVE_PHRASE,
            font=("Apple Chancery", 48),
            fg=CREAM,
            bg=BG,
            wraplength=900,
            justify="center",
        )
        self.hearts = tk.Label(
            self.container,
            text=HEARTS,
            font=("Avenir Next", 36),
            fg=HEART,
            bg=BG,
        )

        self._blink_on = True
        self._blink_job: str | None = None
        self._heart_scale_up = True
        self._heart_job: str | None = None
        self._start_blink()

    def _start_blink(self) -> None:
        self._blink_on = not self._blink_on
        # Simulate flash by toggling fg/bg emphasis
        if self._blink_on:
            self.btn.configure(fg=CREAM, bg=ROSE)
        else:
            self.btn.configure(fg="#ffb3c1", bg="#7a1f35")
        self._blink_job = self.root.after(420, self._start_blink)

    def _stop_blink(self) -> None:
        if self._blink_job is not None:
            self.root.after_cancel(self._blink_job)
            self._blink_job = None

    def _on_click(self) -> None:
        self._stop_blink()
        self.btn.pack_forget()
        self.phrase.pack(pady=(0, 18))
        self.hearts.pack()
        self._pulse_hearts()

    def _pulse_hearts(self) -> None:
        size = 40 if self._heart_scale_up else 32
        self.hearts.configure(font=("Avenir Next", size))
        self._heart_scale_up = not self._heart_scale_up
        self._heart_job = self.root.after(700, self._pulse_hearts)

    def _exit_fullscreen(self, _event: object | None = None) -> None:
        self.root.attributes("-fullscreen", False)

    def run(self) -> None:
        self.root.mainloop()


if __name__ == "__main__":
    LoveApp().run()
