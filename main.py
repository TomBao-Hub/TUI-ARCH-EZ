import curses

STEPS = [
    "1. Disk & Partition",
    "2. Base Config (Timezone / Locale / User)",
    "3. Packages",
    "4. Desktop / WM",
    "5. Review & Install (Dry-Run)",
]

def tui(stdscr):
    curses.curs_set(0)
    idx = 0
    selected = None

    while True:
        stdscr.clear()
        stdscr.addstr(1, 3, "TUI-ARCH-EZ - Minimal Installer Setup", curses.A_BOLD)
        stdscr.addstr(2, 3, "Use Up/Down arrows, Enter to select, q to quit")

        for i, step in enumerate(STEPS):
            attr = curses.A_REVERSE if i == idx else curses.A_NORMAL
            stdscr.addstr(4 + i, 5, step, attr)

        if selected:
            stdscr.addstr(11, 3, f"Selected: {selected}")

        key = stdscr.getch()
        if key == curses.KEY_UP and idx > 0:
            idx -= 1
        elif key == curses.KEY_DOWN and idx < len(STEPS) - 1:
            idx += 1
        elif key in (10, 13):
            selected = STEPS[idx]
        elif key in (ord("q"), ord("Q")):
            break

if __name__ == "__main__":
    curses.wrapper(tui)