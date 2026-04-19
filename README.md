# Calculatrice

Application de calcul en Python avec interface graphique Tkinter.

## Fonctionnalites

- Saisie via boutons: chiffres, operateurs, parenthese et point decimal.
- Saisie clavier: `0-9`, `.`, `+`, `-`, `*`, `/`, `(`, `)`.
- Actions rapides clavier:
  - `Entree`: calculer
  - `Backspace`: supprimer le dernier caractere
  - `Echap`: effacer
- Boutons utilitaires: `C` (effacer), `DEL` (supprimer), `=` (resultat).
- Menu Aide avec:
  - Documentation locale
  - Historique local
  - About

## Prerequis

- Python 3
- Tkinter (generalement inclus avec Python sur macOS)

## Lancer l application

Depuis la racine du projet:

```bash
python3 Calculatrice.py
```

## Documentation

Les pages HTML locales sont disponibles dans `docs/`:

- `docs/documentation.html`
- `docs/historique.html`

## Structure

- `Calculatrice.py`: application principale Tkinter
- `docs/`: documentation HTML et captures
- `scripts/capture_screenshots.sh`: script utilitaire de captures
- `CHANGELOG.md`: historique des modifications

## Depot GitHub

- https://github.com/gregland76/Calculatrice
