import tkinter as tk  # Importation de la bibliothèque tkinter pour créer une interface graphique
from tkinter import messagebox  # Importation de messagebox pour afficher des boîtes de dialogue
import os
import webbrowser

COLORS = {
    "window": "#DDE7F3",
    "card": "#F7FAFF",
    "title": "#24344D",
    "subtitle": "#5B6D87",
    "display_bg": "#FFFFFF",
    "display_fg": "#18263E",
    "number_bg": "#FFFFFF",
    "number_fg": "#24344D",
    "number_active_bg": "#E8F0FC",
    "operator_bg": "#E6EEFF",
    "operator_fg": "#284C8E",
    "operator_active_bg": "#D5E4FF",
    "clear_bg": "#FDE6E8",
    "clear_fg": "#9A3142",
    "clear_active_bg": "#FAD6DB",
    "equal_bg": "#D9F8E4",
    "equal_fg": "#1B6A3D",
    "equal_active_bg": "#C3F2D4",
    "help_bg": "#E8F1FF",
    "help_active_bg": "#D8E7FF",
}

# Fonction pour afficher les informations de l'application
def show_about_message():
    messagebox.showinfo(
        "About",
        "Calculatrice Tkinter\n"
        "Version: 1.0\n"
        "Auteur: Greg\n\n"
        "Application de calcul simple avec operations de base:\n"
        "+, -, *, /"
    )


def open_docs_page(filename, page_name):
    project_dir = os.path.dirname(os.path.abspath(__file__))
    page_path = os.path.join(project_dir, "docs", filename)

    if not os.path.exists(page_path):
        messagebox.showerror("Fichier introuvable", f"{page_name} introuvable:\n{page_path}")
        return

    webbrowser.open_new_tab(f"file://{page_path}")

# Fonction pour ajouter une valeur à l'expression mathématique dans le champ d'entrée
def append_to_expression(value):
    current = entry.get()  # Récupère le contenu actuel du champ d'entrée
    entry.delete(0, tk.END)  # Efface le contenu actuel
    entry.insert(0, current + str(value))  # Ajoute la nouvelle valeur à l'expression

# Fonction pour effacer le champ d'entrée
def clear_entry():
    entry.delete(0, tk.END)


def delete_last_char():
    current = entry.get()
    if current:
        entry.delete(0, tk.END)
        entry.insert(0, current[:-1])

# Fonction pour évaluer l'expression mathématique et afficher le résultat
def calculate():
    try:
        expression = entry.get()  # Récupère l'expression saisie
        if not expression.strip():
            return
        result = eval(expression)  # Évalue l'expression mathématique (attention aux risques de sécurité)
        entry.delete(0, tk.END)  # Efface l'expression actuelle
        entry.insert(0, str(result))  # Affiche le résultat
    except Exception as e:
        # Affiche une boîte de dialogue en cas d'erreur
        messagebox.showerror("Error", "Invalid Expression")


def on_keypress(event):
    key = event.char
    if key in "0123456789.+-*/()":
        append_to_expression(key)
    elif event.keysym in {"Return", "KP_Enter"}:
        calculate()
    elif event.keysym == "BackSpace":
        delete_last_char()
    elif event.keysym == "Escape":
        clear_entry()

# Création de la fenêtre principale
root = tk.Tk()
root.title("Calculatrice")
root.geometry("340x540")
root.resizable(False, False)
root.configure(bg=COLORS["window"])

menu_bar = tk.Menu(root)
help_menu = tk.Menu(menu_bar, tearoff=0)
help_menu.add_command(
    label="Documentation",
    command=lambda: open_docs_page("documentation.html", "Documentation")
)
help_menu.add_command(
    label="Historique",
    command=lambda: open_docs_page("historique.html", "Historique")
)
help_menu.add_separator()
help_menu.add_command(label="About", command=show_about_message)
menu_bar.add_cascade(label="Aide", menu=help_menu)
root.config(menu=menu_bar)

# Carte centrale pour un rendu visuel plus propre
container = tk.Frame(root, bg=COLORS["card"], bd=0, highlightthickness=1, highlightbackground="#CED9EA")
container.pack(padx=14, pady=14, fill="both", expand=True)

header_frame = tk.Frame(container, bg=COLORS["card"])
header_frame.grid(row=0, column=0, columnspan=4, padx=12, pady=(12, 6), sticky="ew")
header_frame.grid_columnconfigure(0, weight=1)

title_label = tk.Label(
    header_frame,
    text="Ma Calculatrice",
    bg=COLORS["card"],
    fg=COLORS["title"],
    font=("Avenir Next", 17, "bold")
)
title_label.grid(row=0, column=0, sticky="w")

subtitle_label = tk.Label(
    header_frame,
    text="Rapide, claire et locale",
    bg=COLORS["card"],
    fg=COLORS["subtitle"],
    font=("Avenir Next", 10)
)
subtitle_label.grid(row=1, column=0, pady=(2, 0), sticky="w")

help_button = tk.Menubutton(
    header_frame,
    text="Aide ▾",
    font=("Avenir Next", 9, "bold"),
    bg=COLORS["help_bg"],
    fg=COLORS["title"],
    activebackground=COLORS["help_active_bg"],
    activeforeground=COLORS["title"],
    relief="flat",
    bd=0,
    padx=10,
    pady=5,
    cursor="hand2"
)
help_button.grid(row=0, column=1, rowspan=2, sticky="e")

help_dropdown = tk.Menu(help_button, tearoff=0)
help_dropdown.add_command(
    label="Documentation",
    command=lambda: open_docs_page("documentation.html", "Documentation")
)
help_dropdown.add_command(
    label="Historique",
    command=lambda: open_docs_page("historique.html", "Historique")
)
help_dropdown.add_separator()
help_dropdown.add_command(label="About", command=show_about_message)
help_button.configure(menu=help_dropdown)

# Création du champ d'entrée pour afficher les expressions et les résultats
display_card = tk.Frame(container, bg=COLORS["display_bg"], bd=0, highlightthickness=1, highlightbackground="#D8E3F2")
display_card.grid(row=1, column=0, columnspan=4, padx=12, pady=(4, 8), sticky="ew")

entry = tk.Entry(
    display_card,
    width=20,
    font=("Avenir Next", 24, "bold"),
    justify="right",
    bd=0,
    relief="flat",
    bg=COLORS["display_bg"],
    fg=COLORS["display_fg"],
    insertbackground=COLORS["display_fg"]
)
entry.pack(fill="x", padx=10, pady=10, ipady=4)


def create_calc_button(parent, text, command, style):
    button = tk.Button(
        parent,
        text=text,
        command=command,
        font=("Avenir Next", 12, "bold"),
        relief="flat",
        bd=0,
        cursor="hand2",
        activeforeground=style["fg"],
        bg=style["bg"],
        fg=style["fg"],
        activebackground=style["active_bg"]
    )
    return button


styles = {
    "number": {
        "bg": COLORS["number_bg"],
        "fg": COLORS["number_fg"],
        "active_bg": COLORS["number_active_bg"],
    },
    "operator": {
        "bg": COLORS["operator_bg"],
        "fg": COLORS["operator_fg"],
        "active_bg": COLORS["operator_active_bg"],
    },
    "clear": {
        "bg": COLORS["clear_bg"],
        "fg": COLORS["clear_fg"],
        "active_bg": COLORS["clear_active_bg"],
    },
    "equal": {
        "bg": COLORS["equal_bg"],
        "fg": COLORS["equal_fg"],
        "active_bg": COLORS["equal_active_bg"],
    },
}


button_layout = [
    ["C", "(", ")", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "DEL", "="],
]


for row_index, row_values in enumerate(button_layout, start=2):
    for col_index, text in enumerate(row_values):
        if text == "C":
            style = styles["clear"]
            command = clear_entry
        elif text == "=":
            style = styles["equal"]
            command = calculate
        elif text == "DEL":
            style = styles["operator"]
            command = delete_last_char
        elif text in {"/", "*", "-", "+", "(", ")"}:
            style = styles["operator"]
            command = lambda t=text: append_to_expression(t)
        else:
            style = styles["number"]
            command = lambda t=text: append_to_expression(t)

        create_calc_button(container, text, command, style).grid(
            row=row_index,
            column=col_index,
            padx=5,
            pady=5,
            ipady=7,
            sticky="nsew"
        )

for column_index in range(4):
    container.grid_columnconfigure(column_index, weight=1)

for row_index in range(2, 7):
    container.grid_rowconfigure(row_index, weight=1)

root.bind("<Key>", on_keypress)
entry.focus_set()

# Lancement de la boucle principale de l'application
if os.getenv("CALC_AUTO_ABOUT") == "1":
    # Option utilitaire pour générer automatiquement une capture de la fenêtre About.
    root.after(600, show_about_message)

root.mainloop()
