# Projet GL_C2 — P3 Chvátal + P4 Branch and Bound

## Structure
- `p3_chvatal/` : fichiers P3 conservés (Chvátal, générateur, tests).
- `p4_branch_bound/` : implémentation exacte Branch and Bound (P4).
- `app.py` : interface web Streamlit pour tester P3 puis P4.

## Installation (Windows PowerShell)
Depuis le dossier `projet_GL_C2` :

```powershell
py -m pip install -r requirements.txt
py -m streamlit run app.py
```

Si `py` n'est pas reconnu, réinstaller Python depuis https://www.python.org/downloads/windows/ en cochant **Add python.exe to PATH**, puis rouvrir PowerShell.

## Tests P3
```powershell
py -m unittest p3_chvatal.test_chvatal -v
```

P4 importe `borne_superieure_initiale` depuis `p3_chvatal/chvatal.py` ; l'heuristique n'est donc pas recopiée dans le code P4.

## Tests P4
```powershell
py -m unittest p4_branch_bound.test_branch_bound -v
```

## Expériences P5 (quelques minutes, environ 400 Mo de mémoire)
```powershell
py p5_experiments/experiences.py
```
