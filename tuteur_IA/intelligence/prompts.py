def explication_generique(theme, classe):
    if classe in ["CE2", "CM1", "CM2"]:
        return f"""
Nous allons comprendre {theme} pas à pas 😊

1️⃣ On commence par un exemple simple  
2️⃣ On explique avec des mots faciles  
3️⃣ On vérifie si tu as compris
"""
    else:
        return f"""
Voici une explication structurée de {theme} :

- définition
- méthode
- exemple
- exercice d’application
"""
