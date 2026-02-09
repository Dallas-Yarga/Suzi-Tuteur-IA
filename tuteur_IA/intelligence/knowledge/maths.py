# intelligence/knowledge/maths.py
# Concepts mathématiques - Primaire et Secondaire

MATHS_CONCEPTS = {
    # ═══════════════════════════════════════════════════════════════════════════
    # ARITHMÉTIQUE
    # ═══════════════════════════════════════════════════════════════════════════
    "addition": {
        "nom": "Addition",
        "symbole": "+",
        "categorie": "arithmetique",
        "keywords": ["+", "addition", "ajouter", "somme", "plus", "additionner", "total", "augmenter"],
        "levels": {
            "decouverte": {
                "definition": "L'addition, c'est quand on met des choses ensemble pour savoir combien on en a en tout ! 🎯",
                "exemple": "🍬 Tu as 2 bonbons + 3 bonbons = 5 bonbons !",
                "exercice": "Tu as 4 billes, ton ami t'en donne 2. Combien as-tu de billes ? 🤔",
                "exercice_reponse": "6",
                "astuce": "💡 Utilise tes doigts pour compter !",
                "pourquoi": "2 + 3 = 5 parce qu'on compte TOUS les objets ensemble.",
                "comment": "Prends le premier nombre, puis compte en ajoutant le deuxième."
            },
            "bases": {
                "definition": "L'addition est une opération qui calcule la somme de plusieurs nombres. Symbole : +",
                "exemple": "  23\n+ 45\n────\n  68\n(3+5=8 pour les unités, 2+4=6 pour les dizaines)",
                "exercice": "Calcule : a) 156 + 243  b) 78 + 45  c) 12 + 38 + 50",
                "exercice_reponse": "a) 399, b) 123, c) 100",
                "astuce": "💡 Commence par les unités (à droite) et n'oublie pas les retenues !",
                "pourquoi": "L'addition représente le regroupement de quantités.",
                "comment": "1) Aligne les chiffres 2) Additionne colonne par colonne 3) Gère les retenues"
            },
            "intermediaire": {
                "definition": "L'addition est une opération notée + avec les propriétés :\n• Commutativité : a + b = b + a\n• Associativité : (a+b)+c = a+(b+c)\n• Élément neutre : a + 0 = a",
                "exemple": "Nombres relatifs : (+5) + (−3) = +2\nFractions : 1/4 + 2/4 = 3/4",
                "exercice": "1) (−8) + (+12) + (−5) = ?\n2) 2/5 + 3/10 = ?\n3) Simplifie : (x+3) + (2x−7)",
                "exercice_reponse": "1) −1, 2) 7/10, 3) 3x−4",
                "astuce": "Signes identiques → on additionne\nSignes différents → on soustrait",
                "pourquoi": "L'addition étend les entiers positifs aux relatifs sur la droite numérique.",
                "comment": "Pour les fractions : même dénominateur, puis additionner les numérateurs."
            },
            "avance": {
                "definition": "(ℝ, +) est un groupe abélien :\n• Associativité • Commutativité • Neutre (0) • Opposé (−a)",
                "exemple": "Complexes : (2+3i) + (4−5i) = 6−2i\nVecteurs : (3,2) + (−1,4) = (2,6)",
                "exercice": "Soit (uₙ) arithmétique, r=3, u₀=5. Calculer S₁₀",
                "exercice_reponse": "S₁₀ = 11×(5+35)/2 = 220",
                "astuce": "Vérifiez chaque axiome pour prouver qu'un ensemble est un groupe.",
                "pourquoi": "Axiomes de Peano : a+0=a et a+S(b)=S(a+b)",
                "comment": "Pour démontrer un groupe : loi interne, associativité, neutre, inverse."
            }
        }
    },
    
    "soustraction": {
        "nom": "Soustraction",
        "symbole": "−",
        "categorie": "arithmetique",
        "keywords": ["−", "-", "soustraction", "soustraire", "moins", "retirer", "enlever", "différence", "ôter"],
        "levels": {
            "decouverte": {
                "definition": "La soustraction, c'est quand on enlève des choses pour savoir combien il en reste ! 🎯",
                "exemple": "🍎 Tu as 5 pommes, tu en manges 2 = il t'en reste 3 !",
                "exercice": "Tu as 7 bonbons, tu en donnes 3. Combien t'en reste-t-il ? 🍬",
                "exercice_reponse": "4",
                "astuce": "💡 Compte à rebours à partir du grand nombre !",
                "pourquoi": "5 − 2 = 3 parce qu'on retire 2 objets des 5.",
                "comment": "Prends le premier nombre, puis enlève le deuxième en comptant à rebours."
            },
            "bases": {
                "definition": "La soustraction calcule la différence entre deux nombres. Symbole : −",
                "exemple": "  85\n− 32\n────\n  53",
                "exercice": "Calcule : a) 245 − 123  b) 100 − 47  c) 503 − 276",
                "exercice_reponse": "a) 122, b) 53, c) 227",
                "astuce": "💡 Si le chiffre du haut est plus petit, emprunte à la colonne suivante !",
                "pourquoi": "La soustraction est l'opération inverse de l'addition.",
                "comment": "1) Aligne les chiffres 2) Soustrais colonne par colonne 3) Emprunte si nécessaire"
            },
            "intermediaire": {
                "definition": "a − b = a + (−b). La soustraction n'est pas commutative : a − b ≠ b − a",
                "exemple": "(+5) − (−3) = (+5) + (+3) = 8\n3/4 − 1/2 = 3/4 − 2/4 = 1/4",
                "exercice": "1) (−12) − (+7) = ?\n2) 5/6 − 1/4 = ?",
                "exercice_reponse": "1) −19, 2) 7/12",
                "astuce": "Soustraire un négatif = ajouter un positif !",
                "pourquoi": "a − b est défini comme l'addition de a et de l'opposé de b.",
                "comment": "Transforme en addition : a − b = a + (−b)"
            },
            "avance": {
                "definition": "La soustraction n'est pas une loi de composition interne associative.",
                "exemple": "Vecteurs : →u − →v = →u + (−→v)",
                "exercice": "Montrer que (a−b)−c ≠ a−(b−c) en général",
                "exercice_reponse": "(a−b)−c = a−b−c mais a−(b−c) = a−b+c",
                "astuce": "La soustraction est définie à partir de l'addition et de l'opposé.",
                "pourquoi": "Contrairement à l'addition, la soustraction ne forme pas un groupe.",
                "comment": "Toujours transformer en addition pour éviter les erreurs de signe."
            }
        }
    },
    
    "multiplication": {
        "nom": "Multiplication",
        "symbole": "×",
        "categorie": "arithmetique",
        "keywords": ["×", "*", "x", "multiplication", "multiplier", "fois", "produit", "table"],
        "levels": {
            "decouverte": {
                "definition": "Multiplier, c'est ajouter plusieurs fois le même nombre ! 🎯",
                "exemple": "3 × 4 = 4 + 4 + 4 = 12\n(3 paquets de 4 bonbons = 12 bonbons)",
                "exercice": "Tu as 5 sacs avec 3 billes chacun. Combien de billes au total ?",
                "exercice_reponse": "15",
                "astuce": "💡 Les tables de multiplication, c'est comme des raccourcis de calcul !",
                "pourquoi": "3 × 4 = 12 car on ajoute 4 trois fois.",
                "comment": "Compte le nombre de groupes × ce qu'il y a dans chaque groupe."
            },
            "bases": {
                "definition": "La multiplication calcule le produit de deux facteurs. Symbole : ×",
                "exemple": "  23\n×  7\n────\n 161\n(3×7=21, on pose 1 retient 2; 2×7=14, +2=16)",
                "exercice": "Calcule : a) 34 × 6  b) 125 × 4  c) 23 × 15",
                "exercice_reponse": "a) 204, b) 500, c) 345",
                "astuce": "💡 Apprends tes tables par cœur ! Et utilise la distributivité.",
                "pourquoi": "La multiplication est une addition répétée.",
                "comment": "Multiplie par chaque chiffre, puis additionne les résultats partiels."
            },
            "intermediaire": {
                "definition": "Propriétés : commutativité, associativité, distributivité sur +, neutre (1), absorbant (0)",
                "exemple": "Relatifs : (−3) × (−4) = 12\nFractions : 2/3 × 3/4 = 6/12 = 1/2",
                "exercice": "1) (−5) × (−7) = ?\n2) 3/4 × 2/5 = ?\n3) Développe : 3(x+2)",
                "exercice_reponse": "1) 35, 2) 6/20 = 3/10, 3) 3x + 6",
                "astuce": "Signes : − × − = +, − × + = −, + × − = −",
                "pourquoi": "La règle des signes vient de la distributivité.",
                "comment": "Fractions : multiplie numérateurs entre eux, dénominateurs entre eux."
            },
            "avance": {
                "definition": "(ℝ*, ×) est un groupe. ℝ avec + et × forme un corps.",
                "exemple": "Complexes : (2+i)(3−i) = 6−2i+3i−i² = 6+i+1 = 7+i",
                "exercice": "Calculer z₁ × z₂ avec z₁ = 2e^(iπ/3), z₂ = 3e^(iπ/6)",
                "exercice_reponse": "z₁×z₂ = 6e^(iπ/2) = 6i",
                "astuce": "En exponentielle : |z₁z₂| = |z₁||z₂| et arg(z₁z₂) = arg(z₁)+arg(z₂)",
                "pourquoi": "La multiplication dans ℝ est distributive sur l'addition.",
                "comment": "Complexes : forme algébrique ou exponentielle selon le contexte."
            }
        }
    },
    
    "division": {
        "nom": "Division",
        "symbole": "÷",
        "categorie": "arithmetique",
        "keywords": ["÷", "/", "division", "diviser", "partager", "quotient", "reste"],
        "levels": {
            "decouverte": {
                "definition": "Diviser, c'est partager en parts égales ! 🎯",
                "exemple": "12 ÷ 3 = 4 (12 bonbons partagés entre 3 amis = 4 chacun)",
                "exercice": "Partage 20 billes entre 4 amis. Combien chacun ?",
                "exercice_reponse": "5",
                "astuce": "💡 Division = multiplication à l'envers !",
                "pourquoi": "12 ÷ 3 = 4 car 3 × 4 = 12.",
                "comment": "Cherche combien de fois le petit nombre entre dans le grand."
            },
            "bases": {
                "definition": "La division calcule combien de fois un nombre entre dans un autre.",
                "exemple": "156 ÷ 12 = 13 (vérif: 13 × 12 = 156)",
                "exercice": "Calcule : a) 144 ÷ 12  b) 255 ÷ 5  c) 168 ÷ 7",
                "exercice_reponse": "a) 12, b) 51, c) 24",
                "astuce": "💡 Vérifie toujours : quotient × diviseur = dividende",
                "pourquoi": "La division est l'opération inverse de la multiplication.",
                "comment": "Division posée : divise, multiplie, soustrais, abaisse."
            },
            "intermediaire": {
                "definition": "a ÷ b = a × (1/b). Attention : division par 0 impossible !",
                "exemple": "Fractions : (2/3) ÷ (4/5) = (2/3) × (5/4) = 10/12 = 5/6",
                "exercice": "1) (−24) ÷ (−6) = ?\n2) (3/4) ÷ (2/3) = ?",
                "exercice_reponse": "1) 4, 2) 9/8",
                "astuce": "Diviser par une fraction = multiplier par son inverse !",
                "pourquoi": "Diviser par b, c'est multiplier par l'inverse de b.",
                "comment": "Fractions : inverse la deuxième fraction puis multiplie."
            },
            "avance": {
                "definition": "La division dans ℝ* est l'opération réciproque de ×. Dans ℂ : z₁/z₂ = z₁×z̄₂/|z₂|²",
                "exemple": "Complexes : (1+i)/(1−i) = (1+i)²/2 = 2i/2 = i",
                "exercice": "Calculer (3+4i)/(1+2i)",
                "exercice_reponse": "(3+4i)(1−2i)/5 = (11−2i)/5",
                "astuce": "Multiplie par le conjugué du dénominateur.",
                "pourquoi": "Division dans ℂ utilise z̄ pour obtenir un dénominateur réel.",
                "comment": "z₁/z₂ : multiplie numérateur et dénominateur par z̄₂."
            }
        }
    },
    
    # ═══════════════════════════════════════════════════════════════════════════
    # GÉOMÉTRIE
    # ═══════════════════════════════════════════════════════════════════════════
    "perimetre": {
        "nom": "Périmètre",
        "symbole": "P",
        "categorie": "geometrie",
        "keywords": ["périmètre", "perimetre", "tour", "contour", "longueur"],
        "levels": {
            "decouverte": {
                "definition": "Le périmètre, c'est faire le tour complet d'une forme ! 🏃",
                "exemple": "Un carré avec des côtés de 3 : P = 3+3+3+3 = 12",
                "exercice": "Quel est le périmètre d'un rectangle de 4 et 2 ?",
                "exercice_reponse": "12",
                "astuce": "💡 Imagine une fourmi qui marche tout autour !",
                "pourquoi": "On additionne tous les côtés.",
                "comment": "Additionne toutes les longueurs des côtés."
            },
            "bases": {
                "definition": "Le périmètre est la somme des longueurs de tous les côtés.",
                "exemple": "Carré : P = 4×c\nRectangle : P = 2×(L+l)\nTriangle : P = a+b+c",
                "exercice": "Périmètre d'un rectangle de L=7cm et l=3cm ?",
                "exercice_reponse": "20 cm",
                "astuce": "💡 Rectangle : P = 2L + 2l = 2(L+l)",
                "pourquoi": "On fait la somme de toutes les longueurs du contour.",
                "comment": "Identifie la forme, applique la formule correspondante."
            },
            "intermediaire": {
                "definition": "Périmètre du cercle : P = 2πr = πd (circonférence)",
                "exemple": "Cercle r=5cm : P = 2×π×5 = 10π ≈ 31.4 cm",
                "exercice": "Périmètre d'un cercle de rayon 3 cm ? (π ≈ 3.14)",
                "exercice_reponse": "≈ 18.84 cm",
                "astuce": "💡 π ≈ 3.14159... Retiens 3.14 pour les calculs simples.",
                "pourquoi": "Le rapport périmètre/diamètre est constant et égal à π.",
                "comment": "P = 2πr avec r le rayon, ou P = πd avec d le diamètre."
            },
            "avance": {
                "definition": "Périmètre d'une courbe paramétrée : L = ∫√(x'²+y'²)dt",
                "exemple": "Ellipse : L ≈ π(a+b)[1 + 3h/(10+√(4−3h))] avec h = (a−b)²/(a+b)²",
                "exercice": "Calculer la longueur de la courbe x=cos(t), y=sin(t), t∈[0,2π]",
                "exercice_reponse": "2π (c'est le cercle unité)",
                "astuce": "Pour un cercle paramétré : L = ∫₀²π r dt = 2πr",
                "pourquoi": "L'intégrale calcule la somme des éléments infinitésimaux ds.",
                "comment": "ds = √(dx² + dy²) = √(x'² + y'²)dt, puis intégrer."
            }
        }
    },
    
    "aire": {
        "nom": "Aire",
        "symbole": "A",
        "categorie": "geometrie",
        "keywords": ["aire", "surface", "carré", "rectangle", "triangle", "cercle", "disque"],
        "levels": {
            "decouverte": {
                "definition": "L'aire, c'est la place que prend une forme à l'intérieur ! 📐",
                "exemple": "Un carré de 3 cases de côté = 9 cases dedans",
                "exercice": "Combien de carrés dans un rectangle 4×3 ?",
                "exercice_reponse": "12",
                "astuce": "💡 Compte les petits carrés à l'intérieur !",
                "pourquoi": "On compte toutes les unités qui remplissent la forme.",
                "comment": "Quadrille et compte tous les petits carrés."
            },
            "bases": {
                "definition": "L'aire mesure la surface en unités² (cm², m²...)",
                "exemple": "Carré : A = c²\nRectangle : A = L × l\nTriangle : A = (b×h)/2",
                "exercice": "Aire d'un rectangle 8cm × 5cm ?",
                "exercice_reponse": "40 cm²",
                "astuce": "💡 N'oublie pas l'unité au carré !",
                "pourquoi": "L×l donne le nombre d'unités carrées qui couvrent la surface.",
                "comment": "Identifie la forme, mesure les dimensions, applique la formule."
            },
            "intermediaire": {
                "definition": "Aire du cercle : A = πr². Parallélogramme : A = base × hauteur",
                "exemple": "Cercle r=4cm : A = π×4² = 16π ≈ 50.27 cm²",
                "exercice": "1) Aire d'un cercle r=5cm?\n2) Aire d'un trapèze (B=8, b=4, h=3)?",
                "exercice_reponse": "1) 25π ≈ 78.5 cm², 2) 18 cm²",
                "astuce": "Trapèze : A = (B+b)×h/2",
                "pourquoi": "A = πr² vient de l'intégration des anneaux infinitésimaux.",
                "comment": "Disque : A = πr². Trapèze : A = (grande base + petite base) × h / 2"
            },
            "avance": {
                "definition": "Aire par intégrale : A = ∫∫ dxdy ou A = ∫[a,b] f(x)dx pour aire sous courbe",
                "exemple": "Aire sous y=x² de 0 à 2 : A = ∫₀² x²dx = [x³/3]₀² = 8/3",
                "exercice": "Calculer l'aire entre y=x et y=x² sur [0,1]",
                "exercice_reponse": "∫₀¹(x−x²)dx = [x²/2 − x³/3]₀¹ = 1/6",
                "astuce": "Aire entre courbes : ∫(f(x)−g(x))dx où f est au-dessus.",
                "pourquoi": "L'intégrale somme les rectangles infinitésimaux f(x)dx.",
                "comment": "1) Identifier les bornes 2) Déterminer quelle courbe est au-dessus 3) Intégrer"
            }
        }
    },
    
    # ═══════════════════════════════════════════════════════════════════════════
    # ALGÈBRE
    # ═══════════════════════════════════════════════════════════════════════════
    "equation": {
        "nom": "Équation",
        "symbole": "=",
        "categorie": "algebre",
        "keywords": ["équation", "equation", "résoudre", "inconnue", "x", "solution", "racine"],
        "levels": {
            "decouverte": {
                "definition": "Une équation, c'est une devinette mathématique ! On cherche le nombre mystère 🔍",
                "exemple": "? + 3 = 7 → Le nombre mystère est 4 !",
                "exercice": "Trouve le nombre : ? + 5 = 12",
                "exercice_reponse": "7",
                "astuce": "💡 Cherche quel nombre avec 3 donne 7.",
                "pourquoi": "Le signe = dit que les deux côtés sont pareils.",
                "comment": "Réfléchis : quel nombre ajouté à 3 fait 7 ?"
            },
            "bases": {
                "definition": "Une équation est une égalité avec une inconnue (souvent x) à trouver.",
                "exemple": "x + 5 = 12 → x = 12 − 5 = 7",
                "exercice": "Résous : 3x = 15",
                "exercice_reponse": "x = 5",
                "astuce": "💡 Ce qu'on fait d'un côté, on le fait de l'autre !",
                "pourquoi": "On isole x en effectuant l'opération inverse.",
                "comment": "1) Isole x 2) Effectue l'opération inverse 3) Vérifie"
            },
            "intermediaire": {
                "definition": "Équation du 1er degré : ax + b = 0 → x = −b/a\nÉquation produit : si A×B = 0 alors A=0 ou B=0",
                "exemple": "2x + 6 = 0 → x = −3\n(x−2)(x+5) = 0 → x=2 ou x=−5",
                "exercice": "Résous : 3x − 7 = 2x + 4",
                "exercice_reponse": "x = 11",
                "astuce": "Équation produit : cherche quand chaque facteur = 0",
                "pourquoi": "On utilise les propriétés des opérations pour isoler x.",
                "comment": "Regroupe les x d'un côté, les nombres de l'autre."
            },
            "avance": {
                "definition": "Équation du 2nd degré : ax²+bx+c=0, Δ=b²−4ac\nSi Δ>0 : x = (−b±√Δ)/(2a)",
                "exemple": "x²−5x+6=0 : Δ=1, x₁=3, x₂=2",
                "exercice": "Résous : 2x² + 3x − 2 = 0",
                "exercice_reponse": "Δ=25, x₁=1/2, x₂=−2",
                "astuce": "Δ>0 : 2 solutions, Δ=0 : 1 solution, Δ<0 : pas de solution réelle",
                "pourquoi": "La formule vient de la complétion du carré.",
                "comment": "1) Calcule Δ 2) Détermine le nombre de solutions 3) Applique la formule"
            }
        }
    },
    
    "fraction": {
        "nom": "Fraction",
        "symbole": "a/b",
        "categorie": "arithmetique",
        "keywords": ["fraction", "numérateur", "dénominateur", "moitié", "tiers", "quart", "simplifier"],
        "levels": {
            "decouverte": {
                "definition": "Une fraction, c'est un gâteau partagé en parts égales ! 🍰",
                "exemple": "1/2 = une moitié (un gâteau coupé en 2, on prend 1 part)",
                "exercice": "Tu manges 2 parts d'une pizza coupée en 4. Quelle fraction as-tu mangée ?",
                "exercice_reponse": "2/4 = 1/2",
                "astuce": "💡 En bas = nombre de parts, en haut = parts qu'on prend",
                "pourquoi": "Le bas dit en combien on coupe, le haut dit combien on prend.",
                "comment": "Compte les parts totales (dénominateur) et les parts prises (numérateur)."
            },
            "bases": {
                "definition": "Une fraction a/b : a est le numérateur, b le dénominateur (b≠0)",
                "exemple": "3/4 : on divise en 4 parts, on en prend 3\n6/8 = 3/4 (simplifié par 2)",
                "exercice": "Simplifie : 12/18",
                "exercice_reponse": "2/3",
                "astuce": "💡 Divise numérateur et dénominateur par leur PGCD",
                "pourquoi": "Simplifier = trouver une fraction équivalente plus simple.",
                "comment": "Trouve le PGCD, divise les deux par ce nombre."
            },
            "intermediaire": {
                "definition": "Addition : même dénominateur requis\nMultiplication : (a/b)×(c/d) = (ac)/(bd)",
                "exemple": "2/3 + 1/4 = 8/12 + 3/12 = 11/12",
                "exercice": "Calcule : (3/5) × (2/7) + 1/2",
                "exercice_reponse": "6/35 + 1/2 = 12/70 + 35/70 = 47/70",
                "astuce": "Addition → PPCM des dénominateurs\nMultiplication → multiplie directement",
                "pourquoi": "On ne peut additionner que des parts de même taille.",
                "comment": "1) Mets au même dénominateur 2) Additionne les numérateurs"
            },
            "avance": {
                "definition": "ℚ = {a/b | a∈ℤ, b∈ℤ*} est un corps (avec + et ×)",
                "exemple": "Décomposition : 7/(x²−1) = A/(x−1) + B/(x+1)",
                "exercice": "Décomposer en éléments simples : (2x+1)/(x²−x)",
                "exercice_reponse": "−1/x + 3/(x−1)",
                "astuce": "Factoriser le dénominateur, puis trouver A et B par identification.",
                "pourquoi": "ℚ est dense dans ℝ et archimédien.",
                "comment": "Décomposition : factoriser, poser la forme, identifier les coefficients."
            }
        }
    }
}
