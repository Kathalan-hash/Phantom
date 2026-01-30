import os
import sys
import time

SEARCH_ROOT = "/storage/emulated/0"

# COLORS
GREEN = "\033[32m"
YELLOW = "\033[33m"
WHITE = "\033[97m"
UNDERLINE = "\033[4m"
RESET = "\033[0m"
CYAN = "\033[36m"

BAR_LEN = 20
LINE_WIDTH = 60
PAGE_SIZE = 5

def clear_screen():
    sys.stdout.write("\033[2J\033[H")
    sys.stdout.flush()

def update_progress(percent):
    filled = int((percent / 100) * BAR_LEN)
    bar = "#" * filled + "." * (BAR_LEN - filled)
    sys.stdout.write(f"\rSearching[{bar}] {percent:3d}% (searching)".ljust(LINE_WIDTH))
    sys.stdout.flush()

def update_attempt(path):
    # Move cursor to line below progress bar and overwrite
    display_path = path
    if len(display_path) > LINE_WIDTH:
        display_path = "..." + display_path[-(LINE_WIDTH-3):]

    sys.stdout.write(f"\033[2K\r{WHITE}{display_path}{RESET}")  # clear line then print
    sys.stdout.flush()
    sys.stdout.write("\033[F")  # move cursor back up to progress bar

def search_files(root_dir, query):
    matches = []
    total_dirs = sum(len(dirs) for _, dirs, _ in os.walk(root_dir)) + 1
    scanned = 0

    for root, dirs, files in os.walk(root_dir):
        scanned += 1
        percent = int((scanned / total_dirs) * 100)
        update_progress(percent)
        sys.stdout.write("\n")  # cursor under progress
        update_attempt(root)

        for f in files:
            if query.lower() in f.lower():
                matches.append((f, os.path.join(root, f)))
    # finish progress
    update_progress(100)
    sys.stdout.write("\n")  # move cursor down after search
    return matches

def show_results(results):
    for i, (name, path) in enumerate(results, 1):
        print(f"[{i}] {GREEN}{UNDERLINE}{name}{RESET}")
        print(f"{YELLOW}Location:{RESET} {WHITE}{path}{RESET}")
        print("+========================+\n")
        if i % PAGE_SIZE == 0 and i != len(results):
            input(CYAN + "Press Enter to show more..." + RESET)

def main():
    clear_screen()
    print(CYAN + "=== FILE SEARCH TOOL ===\n" + RESET)

    filename = input("Enter filename to search: ").strip()
    if not filename:
        print("No filename entered.")
        return

    clear_screen()
    print(CYAN + "Searching...\n" + RESET)

    results = search_files(SEARCH_ROOT, filename)

    clear_screen()
    if not results:
        print("❌ No matching files found")
        return

    print(f"Found {len(results)} file(s)\n")
    show_results(results)

    input(".....press enter to exit.....")

if __name__ == "__main__":
    main()












