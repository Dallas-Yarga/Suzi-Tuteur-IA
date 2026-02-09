# intelligence/concepts.py
# Système de concepts mathématiques avec 4 niveaux d'abstraction

"""
Niveaux d'abstraction :
- decouverte : CP → CE2 (6-8 ans) - Concret, visuel, objets du quotidien
- bases : CM1 → 6e (9-11 ans) - Introduction termes mathématiques
- intermediaire : 5e → 3e (12-14 ans) - Formalisation, premières formules
- avance : 2nde → Terminale (15-18 ans) - Définitions formelles, propriétés
"""

NIVEAUX = {
    "decouverte": {
        "nom": "Découverte",
        "classes": ["CP", "CE1", "CE2"],
        "age_range": "6-8 ans",
        "description": "Explications concrètes avec des objets du quotidien"
    },
    "bases": {
        "nom": "Bases",
        "classes": ["CM1", "CM2", "6e"],
        "age_range": "9-11 ans",
        "description": "Introduction des termes mathématiques simples"
    },
    "intermediaire": {
        "nom": "Intermédiaire",
        "classes": ["5e", "4e", "3e"],
        "age_range": "12-14 ans",
        "description": "Formalisation des concepts et premières formules"
    },
    "avance": {
        "nom": "Avancé",
        "classes": ["2nde", "1ere", "Terminale"],
        "age_range": "15-18 ans",
        "description": "Définitions formelles et propriétés mathématiques"
    }
}

# Mapping classe → niveau
CLASSE_TO_NIVEAU = {
    "CP": "decouverte", "CE1": "decouverte", "CE2": "decouverte",
    "CM1": "bases", "CM2": "bases", "6e": "bases",
    "5e": "intermediaire", "4e": "intermediaire", "3e": "intermediaire",
    "2nde": "avance", "1ere": "avance", "Terminale": "avance"
}

CONCEPTS = {
    "addition": {
        "nom": "Addition",
        "symbole": "+",
        "keywords": ["+", "addition", "ajouter", "ajout", "somme", "plus", "additionner", "total"],
        
        "levels": {
            # ═══════════════════════════════════════════════════════════════
            # NIVEAU 1 : DÉCOUVERTE (CP → CE2)
            # ═══════════════════════════════════════════════════════════════
            "decouverte": {
                "definition": (
                    "L'addition, c'est quand on met des choses ensemble pour savoir "
                    "combien on en a en tout ! 🎯\n\n"
                    "C'est comme rassembler des jouets ou des bonbons dans un même panier."
                ),
                "exemple": (
                    "🍬 Imagine que tu as 2 bonbons dans ta main gauche.\n"
                    "🍬🍬🍬 Et 3 bonbons dans ta main droite.\n\n"
                    "Si tu mets tout ensemble :\n"
                    "🍬🍬 + 🍬🍬🍬 = 🍬🍬🍬🍬🍬\n\n"
                    "Tu comptes : 1, 2, 3, 4, 5 → Il y en a 5 !\n"
                    "Donc : 2 + 3 = 5"
                ),
                "exercice": (
                    "🎮 À toi de jouer !\n\n"
                    "Tu as 4 billes 🔵🔵🔵🔵\n"
                    "Ton ami t'en donne 2 🔵🔵\n\n"
                    "Combien as-tu de billes en tout ? 🤔"
                ),
                "exercice_reponse": "6 billes (4 + 2 = 6)",
                "astuce": (
                    "💡 Astuce magique :\n"
                    "Tu peux utiliser tes doigts pour compter !\n"
                    "Montre 2 doigts ✌️ puis 3 doigts 🖐️ et compte tout."
                ),
                "pourquoi": (
                    "Bonne question ! 👏\n\n"
                    "2 + 3 = 5 parce que si tu prends 2 objets et que tu en ajoutes 3, "
                    "tu as 5 objets en tout.\n\n"
                    "🟢🟢 + 🔵🔵🔵 = 🟢🟢🔵🔵🔵\n\n"
                    "En comptant tous les ronds : 1, 2, 3, 4, 5 → c'est 5 !"
                ),
                "comment": (
                    "Pour faire une addition, c'est facile ! 🌟\n\n"
                    "1️⃣ Prends le premier nombre\n"
                    "2️⃣ Ajoute le deuxième nombre un par un\n"
                    "3️⃣ Compte le total\n\n"
                    "Exemple : 2 + 3\n"
                    "→ Tu pars de 2, puis tu comptes : 3, 4, 5\n"
                    "→ Résultat : 5"
                )
            },
            
            # ═══════════════════════════════════════════════════════════════
            # NIVEAU 2 : BASES (CM1 → 6e)
            # ═══════════════════════════════════════════════════════════════
            "bases": {
                "definition": (
                    "L'addition est une opération mathématique qui permet de calculer "
                    "la somme de deux ou plusieurs nombres. 📐\n\n"
                    "On utilise le symbole + (plus) entre les nombres à additionner.\n"
                    "Le résultat s'appelle la somme."
                ),
                "exemple": (
                    "📝 Exemple avec des nombres :\n\n"
                    "    23\n"
                    "  + 45\n"
                    "  ────\n"
                    "    68\n\n"
                    "On additionne d'abord les unités : 3 + 5 = 8\n"
                    "Puis les dizaines : 2 + 4 = 6\n"
                    "Résultat : 68"
                ),
                "exercice": (
                    "📚 Exercice :\n\n"
                    "Calcule les sommes suivantes :\n"
                    "a) 156 + 243 = ?\n"
                    "b) 78 + 45 = ?\n"
                    "c) 12 + 38 + 50 = ?"
                ),
                "exercice_reponse": "a) 399, b) 123, c) 100",
                "astuce": (
                    "💡 Astuces de calcul :\n\n"
                    "• Commence toujours par les unités (à droite)\n"
                    "• N'oublie pas les retenues !\n"
                    "• Pour vérifier, tu peux additionner dans l'autre sens"
                ),
                "pourquoi": (
                    "L'addition fonctionne parce qu'elle représente le regroupement "
                    "de quantités. 🧮\n\n"
                    "Quand on écrit 2 + 3 = 5, cela signifie que :\n"
                    "• 2 représente une première quantité\n"
                    "• 3 représente une deuxième quantité\n"
                    "• 5 est le total quand on les réunit\n\n"
                    "C'est comme mesurer des longueurs bout à bout !"
                ),
                "comment": (
                    "Méthode pour additionner des grands nombres :\n\n"
                    "1️⃣ Aligne les nombres par leurs chiffres (unités sous unités...)\n"
                    "2️⃣ Additionne colonne par colonne, de droite à gauche\n"
                    "3️⃣ Si le total d'une colonne dépasse 9, pose le chiffre des unités "
                    "et retiens 1 pour la colonne suivante\n\n"
                    "Exemple : 27 + 58\n"
                    "  27\n"
                    "+ 58\n"
                    "────\n"
                    "  85  (7+8=15, on pose 5 et retient 1 ; 2+5+1=8)"
                ),
                "vocabulaire": [
                    ("Somme", "Le résultat d'une addition"),
                    ("Termes", "Les nombres qu'on additionne"),
                    ("Retenue", "Ce qu'on garde pour la colonne suivante")
                ]
            },
            
            # ═══════════════════════════════════════════════════════════════
            # NIVEAU 3 : INTERMÉDIAIRE (5e → 3e)
            # ═══════════════════════════════════════════════════════════════
            "intermediaire": {
                "definition": (
                    "L'addition est une opération mathématique fondamentale, "
                    "notée +, qui associe à deux nombres leur somme.\n\n"
                    "📌 Propriétés essentielles :\n"
                    "• Commutativité : a + b = b + a\n"
                    "• Associativité : (a + b) + c = a + (b + c)\n"
                    "• Élément neutre : a + 0 = a"
                ),
                "exemple": (
                    "📝 Exemples avec différents types de nombres :\n\n"
                    "Entiers relatifs :\n"
                    "  (+5) + (−3) = +2\n"
                    "  (−7) + (−4) = −11\n\n"
                    "Fractions :\n"
                    "  1/4 + 2/4 = 3/4\n"
                    "  1/3 + 1/6 = 2/6 + 1/6 = 3/6 = 1/2\n\n"
                    "Décimaux :\n"
                    "  3.14 + 2.86 = 6.00"
                ),
                "exercice": (
                    "🧮 Exercices :\n\n"
                    "1) Calcule : (−8) + (+12) + (−5)\n"
                    "2) Additionne : 2/5 + 3/10\n"
                    "3) Simplifie : (x + 3) + (2x − 7)"
                ),
                "exercice_reponse": "1) −1, 2) 7/10, 3) 3x − 4",
                "astuce": (
                    "💡 Règles pour les nombres relatifs :\n\n"
                    "• Mêmes signes → on additionne les valeurs, on garde le signe\n"
                    "  Ex: (−3) + (−5) = −8\n\n"
                    "• Signes différents → on soustrait, on prend le signe du plus grand\n"
                    "  Ex: (−7) + (+10) = +3"
                ),
                "pourquoi": (
                    "L'addition sur les nombres relatifs étend naturellement "
                    "l'addition des entiers positifs. 📊\n\n"
                    "Sur une droite numérique :\n"
                    "• Ajouter un positif = se déplacer vers la droite\n"
                    "• Ajouter un négatif = se déplacer vers la gauche\n\n"
                    "    ←−−−−−−−−−−−−−−−−−−−−−−−→\n"
                    "   -3  -2  -1   0   1   2   3\n\n"
                    "(−2) + (+5) : on part de −2 et on avance de 5 → on arrive à +3"
                ),
                "comment": (
                    "Pour additionner des fractions :\n\n"
                    "1️⃣ Trouve le dénominateur commun (PPCM)\n"
                    "2️⃣ Convertis chaque fraction\n"
                    "3️⃣ Additionne les numérateurs\n"
                    "4️⃣ Simplifie si possible\n\n"
                    "Exemple : 1/4 + 1/6\n"
                    "→ PPCM(4,6) = 12\n"
                    "→ 3/12 + 2/12 = 5/12"
                )
            },
            
            # ═══════════════════════════════════════════════════════════════
            # NIVEAU 4 : AVANCÉ (2nde → Terminale)
            # ═══════════════════════════════════════════════════════════════
            "avance": {
                "definition": (
                    "L'addition est une loi de composition interne sur les ensembles "
                    "de nombres (ℕ, ℤ, ℚ, ℝ, ℂ).\n\n"
                    "📐 Définition formelle :\n"
                    "L'addition + : E × E → E est une application qui à tout couple "
                    "(a, b) associe un unique élément noté a + b.\n\n"
                    "🔷 Structure algébrique :\n"
                    "(ℝ, +) est un groupe abélien car :\n"
                    "• Associativité : ∀a,b,c ∈ ℝ, (a+b)+c = a+(b+c)\n"
                    "• Commutativité : ∀a,b ∈ ℝ, a+b = b+a\n"
                    "• Élément neutre : ∃0 ∈ ℝ, ∀a ∈ ℝ, a+0 = a\n"
                    "• Opposé : ∀a ∈ ℝ, ∃(−a) ∈ ℝ, a+(−a) = 0"
                ),
                "exemple": (
                    "📊 Applications avancées :\n\n"
                    "Suites arithmétiques :\n"
                    "  uₙ = u₀ + n·r\n"
                    "  Somme : Sₙ = (n+1)(u₀ + uₙ)/2\n\n"
                    "Nombres complexes :\n"
                    "  (2 + 3i) + (4 − 5i) = 6 − 2i\n\n"
                    "Vecteurs :\n"
                    "  →u + →v = (u₁+v₁, u₂+v₂)\n"
                    "  (3,2) + (−1,4) = (2,6)"
                ),
                "exercice": (
                    "📝 Exercices :\n\n"
                    "1) Soit (uₙ) une suite arithmétique de raison r = 3 et u₀ = 5.\n"
                    "   Calculer S₁₀ = Σ(k=0 à 10) uₖ\n\n"
                    "2) Calculer z₁ + z₂ avec z₁ = 3e^(iπ/4) et z₂ = 2e^(iπ/4)\n\n"
                    "3) Démontrer que (ℤ/nℤ, +) est un groupe cyclique"
                ),
                "exercice_reponse": (
                    "1) S₁₀ = 11×(5+35)/2 = 220, "
                    "2) z₁+z₂ = 5e^(iπ/4) = 5(√2/2 + i√2/2)"
                ),
                "astuce": (
                    "💡 Pour les démonstrations :\n\n"
                    "• Vérifiez chaque axiome un par un\n"
                    "• Pensez aux contre-exemples pour les propriétés fausses\n"
                    "• Utilisez la structure de groupe pour simplifier les calculs\n\n"
                    "Rappel : Un monoïde est un semi-groupe avec élément neutre.\n"
                    "Un groupe est un monoïde où chaque élément a un inverse."
                ),
                "pourquoi": (
                    "D'un point de vue axiomatique (axiomes de Peano) :\n\n"
                    "L'addition dans ℕ est définie récursivement :\n"
                    "• a + 0 = a (cas de base)\n"
                    "• a + S(b) = S(a + b) (où S est le successeur)\n\n"
                    "Ainsi : 2 + 3 = 2 + S(2) = S(2+2) = S(S(2+1)) = S(S(S(2+0)))\n"
                    "      = S(S(S(2))) = S(S(3)) = S(4) = 5\n\n"
                    "Cette définition garantit que l'addition est bien définie "
                    "et satisfait les propriétés attendues."
                ),
                "comment": (
                    "Pour démontrer qu'un ensemble E muni de + est un groupe :\n\n"
                    "1️⃣ Loi interne : ∀a,b ∈ E, a+b ∈ E\n"
                    "2️⃣ Associativité : (a+b)+c = a+(b+c)\n"
                    "3️⃣ Élément neutre : ∃e ∈ E, ∀a, a+e = e+a = a\n"
                    "4️⃣ Symétrique : ∀a ∈ E, ∃a' ∈ E, a+a' = e\n\n"
                    "Si de plus la commutativité est vérifiée, "
                    "le groupe est dit abélien."
                ),
                "theoremes": [
                    ("Théorème de Lagrange", "L'ordre d'un sous-groupe divise l'ordre du groupe"),
                    ("Théorème de Bezout", "∃u,v ∈ ℤ, au + bv = pgcd(a,b)"),
                ]
            }
        }
    }
}


def get_concept(name: str):
    """Récupère un concept par son nom"""
    return CONCEPTS.get(name.lower())


def get_niveau_from_classe(classe: str) -> str:
    """Détermine le niveau d'abstraction à partir de la classe"""
    return CLASSE_TO_NIVEAU.get(classe, "bases")


def get_all_concepts() -> list:
    """Retourne la liste de tous les concepts disponibles"""
    return list(CONCEPTS.keys())


def get_niveau_info(niveau: str) -> dict:
    """Retourne les informations sur un niveau"""
    return NIVEAUX.get(niveau, NIVEAUX["bases"])
