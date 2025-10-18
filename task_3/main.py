import sys
from pathlib import Path
from colorama import Fore, Style, init

init(autoreset=True)


def print_directory_structure(directory: Path, indent: int = 0):
    if not directory.exists():
        print(Fore.RED + f"❌ Шлях '{directory}' не існує.")
        return

    if not directory.is_dir():
        print(Fore.RED + f"⚠️ '{directory}' не є директорією.")
        return

    for item in directory.iterdir():
        if item.is_dir():
            print(" " * indent + Fore.BLUE + f"{item.name}/")
            print_directory_structure(item, indent + 4)
        else:
            print(" " * indent + Fore.GREEN + item.name)


def main():
    if len(sys.argv) < 2:
        print(Fore.YELLOW + "⚠️ Використання: python main.py <шлях_до_директорії>")
        return

    path_arg = sys.argv[1]
    directory = Path(path_arg)

    print(Fore.CYAN + f"📂 Структура директорії: {directory.resolve()}\n")
    print_directory_structure(directory)


if __name__ == "__main__":
    main()
