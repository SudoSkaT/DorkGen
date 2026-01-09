from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.live import Live
from rich.align import Align
from readchar import readkey, key

from categories import CATEGORIES
from owasp_profiles import OWASP_PROFILES
from core import generate_from_category, generate_from_owasp

console = Console()

def render_menu(title, items, index):
    table = Table(title=title)
    table.add_column(" ")
    table.add_column("Opción")

    for i, item in enumerate(items):
        cursor = "▶" if i == index else " "
        style = "bold cyan" if i == index else ""
        table.add_row(cursor, item, style=style)

    return Panel(table, expand=False)

def render_results(dorks, filter_text=""):
    table = Table(title=f"Dorks ({len(dorks)})")
    table.add_column("#", justify="right")
    table.add_column("Dork")

    for i, d in enumerate(dorks, 1):
        if filter_text.lower() in d.lower():
            table.add_row(str(i), d)

    return table

def interactive_menu(title, options):
    index = 0
    with Live(render_menu(title, options, index),
            refresh_per_second=30,
            console=console) as live: 
        while True:
            try:
                k = readkey()
            except KeyboardInterrupt:
                continue

            if k == key.UP:
                index = (index - 1) % len(options)
                live.update(render_menu(title, options, index))
            elif k == key.DOWN:
                index = (index + 1) % len(options)
                live.update(render_menu(title, options, index))
            elif k == key.ENTER:
                return options[index]
            elif k == "q":
                raise SystemExit

def render_dorks(dorks, index, filter_text=""):
    filtered = [d for d in dorks if filter_text.lower() in d.lower()]

    table = Table(title=f"Dorks ({len(filtered)})")
    table.add_column(" ")
    table.add_column("#", justify="right")
    table.add_column("Dork")

    for i, d in enumerate(filtered):
        cursor = "▶" if i == index else " "
        style = "bold cyan" if i == index else ""
        table.add_row(cursor, str(i + 1), d, style=style)

    return Panel(table)

def interactive_dorks(dorks):
    index = 0
    filter_text = ""

    with Live(render_dorks(dorks, index, filter_text),
              refresh_per_second=30,
              console=console) as live:

        while True:
            k = readkey()

            filtered = [d for d in dorks if filter_text.lower() in d.lower()]
            if not filtered:
                index = 0

            if k == key.UP:
                index = (index - 1) % len(filtered)
            elif k == key.DOWN:
                index = (index + 1) % len(filtered)
            elif k == key.ENTER:
                return filtered[index]
            elif k == "/":
                filter_text = console.input("Buscar: ")
                index = 0
            elif k == "q":
                return None

            live.update(render_dorks(dorks, index, filter_text))


def main():
    console.clear()
    console.print(Panel(Align.center("[bold cyan]DorkGen Interactive TUI[/bold cyan]"), expand=False))

    mode = interactive_menu(    
        "Modo",
        ["Categorías", "OWASP Top 10"]
    )

    if mode == "Categorías":
        category = interactive_menu("Categorías", list(CATEGORIES.keys()))
        site = console.input("\nDominio (opcional): ") or None
        dorks = generate_from_category(category, site)
    else:
        profile = interactive_menu("Perfiles OWASP", list(OWASP_PROFILES.keys()))
        site = console.input("\nDominio (opcional): ") or None
        dorks = generate_from_owasp(profile, site)

    filter_text = ""
    selected = interactive_dorks(dorks)

    from preview import preview_dork

    if selected:
        console.print(f"\n[cyan]Ejecutando:[/cyan] {selected}")
        results = preview_dork(selected)

    if not results:
        console.print("[yellow]Sin hallazgos relevantes[/yellow]")
        return
    else: 
        table = Table(title="Hallazgos relevantes")
        table.add_column("Score", justify="right")
        table.add_column("URL")
        table.add_column("Título")

    for r in results:
        table.add_row(str(r["score"]), 
                      r["url"], 
                      r["title"])

    console.print(table)


    if selected:
        console.print(f"\n[bold green]Dork seleccionado:[/bold green] {selected}")


if __name__ == "__main__":
    main()
