"""
Arrowhead Length Illusion — Müller-Lyer Illusion Demo
Two lines of identical length appear different due to arrowhead orientation.
"""

import tkinter as tk
from tkinter import font as tkfont

# ── constants ────────────────────────────────────────────────────────────────
LINE_LENGTH   = 280          # pixels — both lines are always this long
LINE_Y_TOP    = 120          # y-centre of the top line
LINE_Y_BOT    = 220          # y-centre of the bottom line
CANVAS_W      = 640
CANVAS_H      = 340
HEAD_SIZE     = 18           # arrowhead arm length (pixels)
HEAD_ANGLE    = 30           # arrowhead arm angle (degrees)
LINE_COLOR    = "#1a1a2e"
HEAD_COLOR    = "#e94560"
REVEAL_COLOR  = "#2e8b57"
BG_COLOR      = "#f0f4f8"
CANVAS_BG     = "#ffffff"

# ── helpers ──────────────────────────────────────────────────────────────────
import math

def _arrow_points(x, y, direction, inward):
    """
    Return the two tip coordinates of one arrowhead arm.

    x, y        – tip of the line (left end or right end)
    direction   – +1 for right end, -1 for left end
    inward      – True  → fins point inward  (><  style, line looks shorter)
                  False → fins point outward (<<  style, line looks longer)
    """
    # For the RIGHT end:
    #   inward  → arms angle TOWARD the line  (opening faces left)
    #   outward → arms angle AWAY from line   (opening faces right)
    # For the LEFT end mirror by negating direction.
    if inward:
        base_angle = math.pi - HEAD_ANGLE * math.pi / 180  # ~150°
    else:
        base_angle = HEAD_ANGLE * math.pi / 180             # ~30°

    pts = []
    for sign in (+1, -1):
        angle = sign * base_angle
        # rotate the canonical "pointing right" vector by angle,
        # then flip for the left end via `direction`
        dx =  math.cos(angle) * HEAD_SIZE * direction
        dy =  math.sin(angle) * HEAD_SIZE
        pts.append((x + dx, y + dy))
    return pts


def draw_lines(canvas, style):
    """
    Redraw both lines on *canvas* with the given style.
    style: "inward"  →  >--< on top,   <--> on bottom  (classic Müller-Lyer)
           "outward" →  <--> on top,   >--< on bottom
    """
    canvas.delete("all")

    cx = CANVAS_W / 2
    half = LINE_LENGTH / 2

    x_left  = cx - half
    x_right = cx + half

    top_inward = (style == "inward")   # top line uses inward fins

    for row, (y, use_inward) in enumerate(
            [(LINE_Y_TOP, top_inward), (LINE_Y_BOT, not top_inward)]):

        # main line
        canvas.create_line(x_left, y, x_right, y,
                           fill=LINE_COLOR, width=3)

        # arrowhead fins at each end
        for x_end, direction in [(x_left, -1), (x_right, +1)]:
            pts = _arrow_points(x_end, y, direction, use_inward)
            for px, py in pts:
                canvas.create_line(x_end, y, px, py,
                                   fill=HEAD_COLOR, width=2,
                                   capstyle=tk.ROUND)

    # subtle centre marker (hidden ruler)
    canvas.create_line(cx, 10, cx, CANVAS_H - 10,
                       fill="#cccccc", width=1, dash=(4, 6))


# ── main application ─────────────────────────────────────────────────────────
class ArrowheadIllusion(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Arrowhead Length Illusion")
        self.resizable(False, False)
        self.configure(bg=BG_COLOR)

        self._style_var   = tk.StringVar(value="inward")
        self._revealed    = False
        self._reveal_id   = None   # canvas text item id

        self._build_ui()
        self._redraw()

    # ── UI construction ───────────────────────────────────────────────────────
    def _build_ui(self):
        pad = dict(padx=16, pady=8)

        # ── title
        title_font = tkfont.Font(family="Segoe UI", size=15, weight="bold")
        tk.Label(self, text="Müller-Lyer Illusion",
                 font=title_font, bg=BG_COLOR, fg="#1a1a2e").pack(pady=(14, 2))

        # ── subtitle explanation
        sub_font = tkfont.Font(family="Segoe UI", size=9)
        tk.Label(self,
                 text="Both lines are exactly the same length.\n"
                      "The direction of the arrowheads creates the illusion.",
                 font=sub_font, bg=BG_COLOR, fg="#57606a",
                 justify="center").pack(pady=(0, 6))

        # ── canvas
        self._canvas = tk.Canvas(self, width=CANVAS_W, height=CANVAS_H,
                                 bg=CANVAS_BG, highlightthickness=1,
                                 highlightbackground="#d0d7de")
        self._canvas.pack(**pad)

        # ── line labels (left side overlay via canvas)
        self._canvas.create_text(14, LINE_Y_TOP, text="Line A",
                                 anchor="w", fill="#888888",
                                 font=("Segoe UI", 8))
        self._canvas.create_text(14, LINE_Y_BOT, text="Line B",
                                 anchor="w", fill="#888888",
                                 font=("Segoe UI", 8))

        # ── style selector
        ctrl_frame = tk.Frame(self, bg=BG_COLOR)
        ctrl_frame.pack(**pad)

        tk.Label(ctrl_frame, text="Arrowhead style:",
                 bg=BG_COLOR, fg="#1a1a2e",
                 font=("Segoe UI", 10)).grid(row=0, column=0, padx=(0, 10))

        styles = [("Inward  ( >——< / <——> )", "inward"),
                  ("Outward ( <——> / >——< )", "outward")]

        for col, (label, value) in enumerate(styles, start=1):
            rb = tk.Radiobutton(ctrl_frame, text=label,
                                variable=self._style_var, value=value,
                                command=self._on_style_change,
                                bg=BG_COLOR, fg="#1a1a2e",
                                activebackground=BG_COLOR,
                                font=("Segoe UI", 10),
                                selectcolor="#cfe2ff")
            rb.grid(row=0, column=col, padx=8)

        # ── reveal / hide button
        btn_frame = tk.Frame(self, bg=BG_COLOR)
        btn_frame.pack(pady=(0, 14))

        self._reveal_btn = tk.Button(
            btn_frame,
            text="Reveal True Length",
            command=self._toggle_reveal,
            bg="#3b82d4", fg="white",
            activebackground="#2563eb", activeforeground="white",
            font=("Segoe UI", 10, "bold"),
            relief="flat", padx=18, pady=6, cursor="hand2"
        )
        self._reveal_btn.pack()

        # ── status label
        self._status = tk.Label(self, text="", bg=BG_COLOR,
                                fg=REVEAL_COLOR,
                                font=("Segoe UI", 10, "italic"))
        self._status.pack(pady=(0, 10))

    # ── event handlers ────────────────────────────────────────────────────────
    def _on_style_change(self):
        if self._revealed:
            # hide reveal before switching so the overlay stays accurate
            self._hide_reveal()
        self._redraw()

    def _toggle_reveal(self):
        if self._revealed:
            self._hide_reveal()
        else:
            self._show_reveal()

    def _show_reveal(self):
        self._revealed = True
        self._reveal_btn.config(text="Hide Reveal")

        cx = CANVAS_W / 2
        # draw measurement brackets for each line
        for y in (LINE_Y_TOP, LINE_Y_BOT):
            half = LINE_LENGTH / 2
            # bracket ticks
            for x in (cx - half, cx + half):
                self._canvas.create_line(x, y - 12, x, y + 12,
                                         fill=REVEAL_COLOR, width=2,
                                         tags="reveal")
            # dimension label
            self._canvas.create_text(cx, y - 22,
                                     text=f"{LINE_LENGTH} px",
                                     fill=REVEAL_COLOR,
                                     font=("Segoe UI", 9, "bold"),
                                     tags="reveal")

        self._status.config(
            text=f"✓  Line A = {LINE_LENGTH} px  |  Line B = {LINE_LENGTH} px  "
                 f"— They are equal!"
        )

    def _hide_reveal(self):
        self._revealed = False
        self._reveal_btn.config(text="Reveal True Length")
        self._canvas.delete("reveal")
        self._status.config(text="")

    def _redraw(self):
        draw_lines(self._canvas, self._style_var.get())
        # re-add static labels (draw_lines clears the canvas)
        self._canvas.create_text(14, LINE_Y_TOP, text="Line A",
                                 anchor="w", fill="#888888",
                                 font=("Segoe UI", 8))
        self._canvas.create_text(14, LINE_Y_BOT, text="Line B",
                                 anchor="w", fill="#888888",
                                 font=("Segoe UI", 8))


# ── entry point ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app = ArrowheadIllusion()
    app.mainloop()
