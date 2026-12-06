#!/usr/bin/env python3
"""Fullscreen Italian surprise app — Mac-friendly (tkinter)."""

from __future__ import annotations

import tkinter as tk

BUTTON_LABEL = "CLICCA QUI"
LOVE_PHRASE = "TI AMO, DAL TUO ROMPINO"
HEARTS = "♥  ❤️  ♥  ❤️  ♥"

BG = "#FFE14A"  # bright yellow
ROSE = "#ff4d6d"
CREAM = "#fff5f7"
INK = "#7a1028"  # readable on yellow
HEART = "#ff2d55"
BTN_FONT = "Avenir Next"
BTN_SIZE_MIN = 32
BTN_SIZE_MAX = 44


class LoveApp:
    def __init__(self) -> None:
        self.root = tk.Tk()
        self.root.title("CLICCA QUI")
        self.root.configure(bg=BG)
        # Build widgets BEFORE fullscreen. On macOS Aqua, entering fullscreen
        # first often leaves Button.command unable to receive clicks.
        self.root.bind("<Escape>", self._exit_fullscreen)
        self.root.bind("<Command-q>", lambda _e: self.root.destroy())
        self.root.bind("<Command-w>", lambda _e: self.root.destroy())

        self.container = tk.Frame(self.root, bg=BG)
        self.container.place(relx=0.5, rely=0.5, anchor="center")

        self.btn = tk.Button(
            self.container,
            text=BUTTON_LABEL,
            font=(BTN_FONT, BTN_SIZE_MIN, "bold"),
            fg=CREAM,
            bg=ROSE,
            activeforeground=CREAM,
            activebackground="#c9184a",
            relief="flat",
            bd=0,
            padx=40,
            pady=22,
            cursor="hand2",
            takefocus=1,
            command=self._on_click,
        )
        self.btn.pack()
        # Redundant binds: fullscreen on macOS sometimes swallows Button.command
        self.btn.bind("<ButtonRelease-1>", self._on_button_event)
        self.btn.bind("<space>", self._on_button_event)
        self.btn.bind("<Return>", self._on_button_event)
        self.btn.bind("<KP_Enter>", self._on_button_event)

        self.phrase = tk.Label(
            self.container,
            text=LOVE_PHRASE,
            font=("Apple Chancery", 48),
            fg=INK,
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

        self._revealed = False
        self._pulse_growing = True
        self._pulse_job: str | None = None
        self._heart_scale_up = True
        self._heart_job: str | None = None
        self._focus_jobs: list[str] = []
        self._start_pulse()

        # Enter fullscreen only after the button exists, then force key window focus.
        self.root.update_idletasks()
        try:
            self.root.attributes("-fullscreen", True)
        except tk.TclError:
            self._maximize_fallback()
        try:
            self.root.attributes("-topmost", True)
        except tk.TclError:
            pass
        self._focus_jobs.append(self.root.after(30, self._ensure_clickable))
        self._focus_jobs.append(self.root.after(200, self._ensure_clickable))
        self.root.protocol("WM_DELETE_WINDOW", self._shutdown)

    def _maximize_fallback(self) -> None:
        """If -fullscreen is unavailable, cover the screen with geometry."""
        try:
            self.root.state("zoomed")
        except tk.TclError:
            w = self.root.winfo_screenwidth()
            h = self.root.winfo_screenheight()
            self.root.geometry(f"{w}x{h}+0+0")

    def _ensure_clickable(self) -> None:
        if self._revealed:
            return
        try:
            self.root.lift()
            self.root.focus_force()
            self.btn.focus_set()
        except tk.TclError:
            pass

    def _start_pulse(self) -> None:
        """Pulse CLICCA QUI via font scale + opacity-like fg fade (tk has no real opacity)."""
        if self._revealed:
            return
        self._pulse_growing = not self._pulse_growing
        size = BTN_SIZE_MAX if self._pulse_growing else BTN_SIZE_MIN
        # Brighter / fuller when large; softer when small ≈ opacity pulse
        if self._pulse_growing:
            fg, bg, pad_x, pad_y = CREAM, ROSE, 48, 26
        else:
            fg, bg, pad_x, pad_y = "#ffd0d8", "#e83a5c", 36, 18
        try:
            self.btn.configure(
                font=(BTN_FONT, size, "bold"),
                fg=fg,
                bg=bg,
                padx=pad_x,
                pady=pad_y,
            )
        except tk.TclError:
            return
        self._pulse_job = self.root.after(380, self._start_pulse)

    def _stop_pulse(self) -> None:
        if self._pulse_job is not None:
            self.root.after_cancel(self._pulse_job)
            self._pulse_job = None

    def _cancel_focus_jobs(self) -> None:
        for job in self._focus_jobs:
            try:
                self.root.after_cancel(job)
            except (tk.TclError, ValueError):
                pass
        self._focus_jobs.clear()

    def _shutdown(self) -> None:
        self._revealed = True
        self._stop_pulse()
        self._cancel_focus_jobs()
        if self._heart_job is not None:
            try:
                self.root.after_cancel(self._heart_job)
            except (tk.TclError, ValueError):
                pass
            self._heart_job = None
        self.root.destroy()

    def _on_button_event(self, _event: object | None = None) -> str | None:
        self._on_click()
        return "break"

    def _on_click(self) -> None:
        if self._revealed:
            return
        self._revealed = True
        self._stop_pulse()
        self._cancel_focus_jobs()
        self.btn.pack_forget()
        self.phrase.pack(pady=(0, 18))
        self.hearts.pack()
        try:
            self.root.attributes("-topmost", False)
        except tk.TclError:
            pass
        self._pulse_hearts()

    def _pulse_hearts(self) -> None:
        size = 40 if self._heart_scale_up else 32
        try:
            self.hearts.configure(font=("Avenir Next", size))
        except tk.TclError:
            return
        self._heart_scale_up = not self._heart_scale_up
        self._heart_job = self.root.after(700, self._pulse_hearts)

    def _exit_fullscreen(self, _event: object | None = None) -> None:
        try:
            self.root.attributes("-fullscreen", False)
        except tk.TclError:
            pass

    def run(self) -> None:
        self.root.mainloop()


if __name__ == "__main__":
    LoveApp().run()
