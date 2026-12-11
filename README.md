# Arrowhead Length Illusion

A Python / Tkinter demonstration of the **Müller-Lyer illusion** — one of the most famous optical illusions in perception psychology.

---

## What is the Müller-Lyer Illusion?

Two lines of **identical length** appear to be different lengths depending on whether the arrowheads at their ends point **inward** or **outward**.

```
Inward  fins  ( >————< )  →  line appears shorter
Outward fins  ( <————> )  →  line appears longer
```

Even knowing the lines are equal, the brain is tricked by the angular context created by the arrowheads.

---

## Files

| File | Purpose |
|------|---------|
| `main.py` | Full application — drawing, UI, and logic |
| `README.md` | This document |

---

## Requirements

- Python 3.8 or later  
- Tkinter (included in the standard Python distribution)

No third-party packages are needed.

---

## Running the App

```bash
python main.py
```

---

## How to Use

1. **Choose a style** using the radio buttons:
   - **Inward** — Line A gets `>——<` fins, Line B gets `<——>` fins.
   - **Outward** — Line A gets `<——>` fins, Line B gets `>——<` fins.
2. Compare the two lines. One will likely *look* longer.
3. Click **Reveal True Length** to overlay pixel-accurate measurement brackets confirming both lines are **280 px**.
4. Click **Hide Reveal** to return to the illusion view.
5. Switch styles and repeat to see the effect reverse.

---

## Implementation Notes

- Both lines are drawn with `LINE_LENGTH = 280` pixels — guaranteed equal.
- Arrowhead fins are drawn as two `Canvas.create_line` calls per end, using trigonometry (`math.cos` / `math.sin`) at ±30°.
- The **Reveal** overlay uses `canvas.create_line` bracket ticks and text tagged `"reveal"` so they can be removed cleanly without redrawing the lines.
- Only Python built-in libraries are used (`tkinter`, `math`).
