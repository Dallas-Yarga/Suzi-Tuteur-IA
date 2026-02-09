# intelligence/knowledge/cp_content.py
# Contenu pédagogique pour le module CP (6 ans)
# Tout est basé sur le visuel et l'audio

import random

# Emojis pour les exercices de comptage/maths
OBJECTS = {
    "pomme": "🍎",
    "etoile": "⭐",
    "chat": "🐱",
    "voiture": "🚗",
    "ballon": "⚽",
    "fleur": "🌸",
    "bonbon": "🍬",
    "poisson": "🐟",
    "banane": "🍌",
    "coeur": "❤️"
}

# ═══════════════════════════════════════════════════════════════════════════
# MATHS - COMPTAGE
# ═══════════════════════════════════════════════════════════════════════════

def get_counting_exercise():
    """Génère un exercice de comptage (1 à 9)"""
    number = random.randint(1, 9)
    obj_name, obj_emoji = random.choice(list(OBJECTS.items()))
    
    # Générer les options incorrectes
    options = [number]
    while len(options) < 4:
        wrong = random.randint(1, 9)
        if wrong not in options:
            options.append(wrong)
    random.shuffle(options)
    
    return {
        "type": "counting",
        "question_audio": f"Combien y a-t-il de {obj_name}s ?",
        "question_visual": {
            "emoji": obj_emoji,
            "count": number
        },
        "options": [
            {"value": val, "label": str(val), "image": None} for val in options
        ],
        "correct_value": number,
        "success_message": "Bravo ! Tu sais bien compter ! 🎉"
    }

# ═══════════════════════════════════════════════════════════════════════════
# MATHS - ADDITION
# ═══════════════════════════════════════════════════════════════════════════

def get_addition_exercise():
    """Génère un exercice d'addition simple (somme <= 10)"""
    a = random.randint(1, 5)
    b = random.randint(1, 5)
    result = a + b
    
    obj_name, obj_emoji = random.choice(list(OBJECTS.items()))
    
    # Générer les options incorrectes (sommes proches)
    options = [result]
    while len(options) < 4:
        wrong = random.randint(max(2, result-3), min(10, result+3))
        if wrong not in options:
            options.append(wrong)
    random.shuffle(options)
    
    return {
        "type": "addition",
        "question_audio": f"Combien font {a} {obj_name}s plus {b} {obj_name}s ?",
        "question_visual": {
            "emoji": obj_emoji,
            "left": a,
            "right": b,
            "operator": "+"
        },
        "options": [
            {"value": val, "label": str(val), "image": None} for val in options
        ],
        "correct_value": result,
        "success_message": "Excellent ! Tu es un champion des maths ! 🏆"
    }

# ═══════════════════════════════════════════════════════════════════════════
# LECTURE - LETTRES
# ═══════════════════════════════════════════════════════════════════════════

LETTRES = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
VOYELLES = ["A", "E", "I", "O", "U"]
CONSONNES = ["B", "C", "D", "F", "G", "H", "J", "K", "L", "M", "N", "P", "R", "S", "T", "V"]

def get_letter_exercise():
    """Reconnaissance de lettres"""
    target = random.choice(LETTRES)
    
    # Options (autres lettres)
    options = [target]
    while len(options) < 4:
        wrong = random.choice(LETTRES)
        if wrong not in options:
            options.append(wrong)
    random.shuffle(options)
    
    return {
        "type": "letter",
        "question_audio": f"Montre-moi la lettre {target}",
        "question_visual": {
            "text": f"Trouve le {target}",
            "target": target
        },
        "options": [
            {"value": l, "label": l, "image": None} for l in options
        ],
        "correct_value": target,
        "success_message": f"Super ! C'est bien la lettre {target} ! 🅰️"
    }

# ═══════════════════════════════════════════════════════════════════════════
# LECTURE - VOYELLES
# ═══════════════════════════════════════════════════════════════════════════

def get_vowel_exercise():
    """Identifier les voyelles parmi d'autres lettres"""
    target = random.choice(VOYELLES)
    
    # Options: 1 voyelle (correcte) + 3 consonnes
    options = [target]
    while len(options) < 4:
        wrong = random.choice(CONSONNES)
        if wrong not in options:
            options.append(wrong)
    random.shuffle(options)
    
    return {
        "type": "vowel",
        "question_audio": f"Quelle est la voyelle ? Les voyelles sont A, E, I, O, U. Trouve la voyelle !",
        "question_visual": {
            "text": "🎵 Trouve la voyelle !",
            "hint": "A E I O U = voyelles",
            "target": target
        },
        "options": [
            {"value": l, "label": l, "image": None} for l in options
        ],
        "correct_value": target,
        "success_message": f"Bravo ! {target} est bien une voyelle ! 🎶"
    }

# ═══════════════════════════════════════════════════════════════════════════
# LECTURE - SYLLABES
# ═══════════════════════════════════════════════════════════════════════════

SYLLABES_SIMPLES = [
    ("MA", "M + A = ?", "🏠"),  # Maison
    ("PA", "P + A = ?", "👨"),  # Papa
    ("LA", "L + A = ?", "🌙"),  # Lune
    ("TA", "T + A = ?", "🍰"),  # Tarte
    ("SA", "S + A = ?", "👜"),  # Sac
    ("RA", "R + A = ?", "🐀"),  # Rat
    ("BA", "B + A = ?", "🚗"),  # Bateau -> voiture
    ("FA", "F + A = ?", "👨‍👩‍👧"),  # Famille
    ("MI", "M + I = ?", "🐱"),  # Minou
    ("PI", "P + I = ?", "🦶"),  # Pied
    ("LI", "L + I = ?", "📖"),  # Livre
    ("TI", "T + I = ?", "🐯"),  # Tigre
    ("RI", "R + I = ?", "😄"),  # Rire
    ("BI", "B + I = ?", "💎"),  # Bijou
    ("MO", "M + O = ?", "🏍️"),  # Moto
    ("PO", "P + O = ?", "🐔"),  # Poule
    ("LO", "L + O = ?", "🐺"),  # Loup
    ("TO", "T + O = ?", "🍅"),  # Tomate
    ("RO", "R + O = ?", "👗"),  # Robe
    ("BO", "B + O = ?", "🥊"),  # Boxe
    ("MU", "M + U = ?", "🧱"),  # Mur
    ("PU", "P + U = ?", "🪰"),  # Puce
    ("LU", "L + U = ?", "🌙"),  # Lune
    ("TU", "T + U = ?", "🎺"),  # Tube
    ("RU", "R + U = ?", "🛤️"),  # Rue
    ("ME", "M + E = ?", "🌊"),  # Mer
    ("PE", "P + E = ?", "👨"),  # Père
    ("LE", "L + E = ?", "📖"),  # Lire
    ("TE", "T + E = ?", "🍵"),  # Thé
    ("SE", "S + E = ?", "🔑"),  # Serrure
]

def get_syllable_exercise():
    """Former des syllabes simples (consonne + voyelle)"""
    target_data = random.choice(SYLLABES_SIMPLES)
    syllabe = target_data[0]
    question = target_data[1]
    emoji = target_data[2]
    
    consonne = syllabe[0]
    voyelle = syllabe[1]
    
    # Générer des mauvaises syllabes
    options = [syllabe]
    while len(options) < 4:
        wrong_voyelle = random.choice(VOYELLES)
        wrong_syllabe = consonne + wrong_voyelle
        if wrong_syllabe not in options:
            options.append(wrong_syllabe)
    random.shuffle(options)
    
    return {
        "type": "syllable",
        "question_audio": f"{consonne} plus {voyelle}, ça fait quoi ? {consonne} plus {voyelle} ?",
        "question_visual": {
            "text": question,
            "emoji": emoji,
            "hint": f"{consonne} + {voyelle} = ?"
        },
        "options": [
            {"value": s, "label": s, "image": None} for s in options
        ],
        "correct_value": syllabe,
        "success_message": f"Excellent ! {consonne} + {voyelle} = {syllabe} ! 📚"
    }

# ═══════════════════════════════════════════════════════════════════════════
# VOCABULAIRE - FAMILLE
# ═══════════════════════════════════════════════════════════════════════════

FAMILLE_VOCAB = [
    {"mot": "PAPA", "emoji": "👨", "audio": "C'est le papa, le père de la famille"},
    {"mot": "MAMAN", "emoji": "👩", "audio": "C'est la maman, la mère de la famille"},
    {"mot": "FRÈRE", "emoji": "👦", "audio": "C'est le frère, un garçon de la même famille"},
    {"mot": "SŒUR", "emoji": "👧", "audio": "C'est la sœur, une fille de la même famille"},
    {"mot": "BÉBÉ", "emoji": "👶", "audio": "C'est le bébé, le plus petit de la famille"},
    {"mot": "GRAND-PÈRE", "emoji": "👴", "audio": "C'est le grand-père, le papa de papa ou maman"},
    {"mot": "GRAND-MÈRE", "emoji": "👵", "audio": "C'est la grand-mère, la maman de papa ou maman"},
    {"mot": "ONCLE", "emoji": "👨‍🦱", "audio": "C'est l'oncle, le frère de papa ou maman"},
    {"mot": "TANTE", "emoji": "👩‍🦱", "audio": "C'est la tante, la sœur de papa ou maman"},
    {"mot": "COUSIN", "emoji": "🧒", "audio": "C'est le cousin, l'enfant de l'oncle ou la tante"},
]

def get_family_exercise():
    """Vocabulaire de la famille"""
    target = random.choice(FAMILLE_VOCAB)
    
    # Options: le bon membre + 2 autres
    options = [{"value": target["mot"], "label": target["emoji"], "text": target["mot"]}]
    
    used = [target["mot"]]
    while len(options) < 3:
        wrong = random.choice(FAMILLE_VOCAB)
        if wrong["mot"] not in used:
            options.append({"value": wrong["mot"], "label": wrong["emoji"], "text": wrong["mot"]})
            used.append(wrong["mot"])
    
    random.shuffle(options)
    
    return {
        "type": "family",
        "question_audio": f"Qui est-ce ? {target['audio']}. Montre-moi !",
        "question_visual": {
            "header": "👨‍👩‍👧‍👦 La Famille",
            "text": target["audio"],
            "target_emoji": target["emoji"]
        },
        "options": options,
        "correct_value": target["mot"],
        "success_message": f"Bravo ! C'est bien {target['mot']} {target['emoji']} ! 👪"
    }

# ═══════════════════════════════════════════════════════════════════════════
# LECTURE - MOTS (PREMIÈRE LETTRE)
# ═══════════════════════════════════════════════════════════════════════════

MOTS_SIMPLES = [
    {"mot": "AVION", "img": "✈️", "lettre": "A"},
    {"mot": "BATEAU", "img": "⛵", "lettre": "B"},
    {"mot": "CHAT", "img": "🐱", "lettre": "C"},
    {"mot": "DINOSAURE", "img": "🦖", "lettre": "D"},
    {"mot": "ÉLÉPHANT", "img": "🐘", "lettre": "E"},
    {"mot": "FLEUR", "img": "🌸", "lettre": "F"},
    {"mot": "GIRAFE", "img": "🦒", "lettre": "G"},
    {"mot": "HÉLICOPTÈRE", "img": "🚁", "lettre": "H"},
    {"mot": "IGLOO", "img": "❄️", "lettre": "I"},
    {"mot": "JARDIN", "img": "🏡", "lettre": "J"},
    {"mot": "KANGOUROU", "img": "🦘", "lettre": "K"},
    {"mot": "LION", "img": "🦁", "lettre": "L"},
    {"mot": "MAISON", "img": "🏠", "lettre": "M"},
    {"mot": "NUAGE", "img": "☁️", "lettre": "N"},
    {"mot": "OISEAU", "img": "🐦", "lettre": "O"},
    {"mot": "POMME", "img": "🍎", "lettre": "P"},
    {"mot": "QUILL", "img": "🎳", "lettre": "Q"},
    {"mot": "ROBOT", "img": "🤖", "lettre": "R"},
    {"mot": "SOLEIL", "img": "☀️", "lettre": "S"},
    {"mot": "TORTUE", "img": "🐢", "lettre": "T"},
    {"mot": "USINE", "img": "🏭", "lettre": "U"},
    {"mot": "VÉLO", "img": "🚲", "lettre": "V"},
    {"mot": "WAGON", "img": "🚃", "lettre": "W"},
    {"mot": "XYLOPHONE", "img": "🎹", "lettre": "X"},
    {"mot": "YOYO", "img": "🪀", "lettre": "Y"},
    {"mot": "ZÈBRE", "img": "🦓", "lettre": "Z"},
    {"mot": "ANANAS", "img": "🍍", "lettre": "A"},
    {"mot": "BALLON", "img": "⚽", "lettre": "B"},
    {"mot": "CITRON", "img": "🍋", "lettre": "C"},
    {"mot": "DAUPHIN", "img": "🐬", "lettre": "D"},
    {"mot": "ÉTOILE", "img": "⭐", "lettre": "E"},
    {"mot": "Fraise", "img": "🍓", "lettre": "F"},
    {"mot": "GÂTEAU", "img": "🎂", "lettre": "G"},
    {"mot": "HIBOU", "img": "🦉", "lettre": "H"},
    {"mot": "ÎLE", "img": "🏝️", "lettre": "I"},
    {"mot": "JOUET", "img": "🧸", "lettre": "J"},
    {"mot": "KOALA", "img": "🐨", "lettre": "K"},
    {"mot": "LIVRE", "img": "📖", "lettre": "L"},
    {"mot": "MOTO", "img": "🏍️", "lettre": "M"},
    {"mot": "NID", "img": "🪺", "lettre": "N"},
    {"mot": "ORANGE", "img": "🍊", "lettre": "O"},
    {"mot": "PAPILLON", "img": "🦋", "lettre": "P"},
    {"mot": "QUILLE", "img": "🎳", "lettre": "Q"},
    {"mot": "RENARD", "img": "🦊", "lettre": "R"},
    {"mot": "SERPENT", "img": "🐍", "lettre": "S"},
    {"mot": "TIGRE", "img": "🐯", "lettre": "T"},
    {"mot": "UNIFORME", "img": "🥋", "lettre": "U"},
    {"mot": "VACHE", "img": "🐮", "lettre": "V"},
    {"mot": "WIFI", "img": "📶", "lettre": "W"},
    {"mot": "XYLOPHONE", "img": "🎹", "lettre": "X"},
    {"mot": "YOGA", "img": "🧘", "lettre": "Y"},
    {"mot": "ZOO", "img": "🦁", "lettre": "Z"},
]

def get_word_exercise():
    """Quel mot commence par la lettre... ?"""
    target_data = random.choice(MOTS_SIMPLES)
    lettre = target_data["lettre"]
    
    # Options de mots (images)
    correct_opt = {"value": target_data["mot"], "label": target_data["img"], "text": target_data["mot"]}
    options = [correct_opt]
    
    used_letters = [lettre]
    while len(options) < 3: # 3 choix pour simplifier
        wrong_data = random.choice(MOTS_SIMPLES)
        if wrong_data["lettre"] not in used_letters:
            options.append({
                "value": wrong_data["mot"], 
                "label": wrong_data["img"],
                "text": wrong_data["mot"]
            })
            used_letters.append(wrong_data["lettre"])
            
    random.shuffle(options)
    
    return {
        "type": "word",
        "question_audio": f"Quel mot commence par la lettre {lettre} ?",
        "question_visual": {
            "header": f"La lettre {lettre}",
            "text": "Choisis l'image"
        },
        "options": options,
        "correct_value": target_data["mot"],
        "success_message": f"Bravo ! {target_data['mot']} commence par {lettre}. 🎈"
    }

# ═══════════════════════════════════════════════════════════════════════════
# MATHS - SOUSTRACTION
# ═══════════════════════════════════════════════════════════════════════════

def get_subtraction_exercise():
    """Génère un exercice de soustraction simple (a - b)"""
    a = random.randint(2, 9)
    b = random.randint(1, a - 1) # Assurer résultat > 0
    result = a - b
    
    obj_name, obj_emoji = random.choice(list(OBJECTS.items()))
    
    # Générer les options incorrectes
    options = [result]
    while len(options) < 4:
        wrong = random.randint(1, 9)
        if wrong not in options:
            options.append(wrong)
    random.shuffle(options)
    
    return {
        "type": "subtraction",
        "question_audio": f"Si j'ai {a} {obj_name}s et que j'en retire {b}, combien il en reste ?",
        "question_visual": {
            "emoji": obj_emoji,
            "total": a,
            "remove": b,
            "operator": "-"
        },
        "options": [
            {"value": val, "label": str(val), "image": None} for val in options
        ],
        "correct_value": result,
        "success_message": "Tu es très fort en calcul ! 🤓"
    }

# ═══════════════════════════════════════════════════════════════════════════
# LECTURE - HISTOIRES DRÔLES
# ═══════════════════════════════════════════════════════════════════════════

HISTOIRES = [
    {
        "titre": "Le Chat qui volait",
        "texte": "Un petit chat veut voler comme un oiseau. Il saute du canapé... BOOM ! Il atterrit sur un coussin tout doux.",
        "question": "Où atterrit le chat ?",
        "reponse": "coussin",
        "options": [
            {"value": "coussin", "label": "🛋️", "text": "Coussin"},
            {"value": "arbre", "label": "🌳", "text": "Arbre"},
            {"value": "eau", "label": "💧", "text": "Eau"}
        ]
    },
    {
        "titre": "La Tortue rapide",
        "texte": "Une tortue met des baskets rouges. Elle court très vite et dépasse le lapin qui dort !",
        "question": "Qui dort ?",
        "reponse": "lapin",
        "options": [
            {"value": "lapin", "label": "🐰", "text": "Lapin"},
            {"value": "tortue", "label": "🐢", "text": "Tortue"},
            {"value": "escargot", "label": "🐌", "text": "Escargot"}
        ]
    },
    {
        "titre": "L'Éléphant timide",
        "texte": "L'éléphant a peur d'une petite souris. La souris rigole et lui offre un fromage.",
        "question": "Qu'offre la souris ?",
        "reponse": "fromage",
        "options": [
            {"value": "fromage", "label": "🧀", "text": "Fromage"},
            {"value": "fleur", "label": "🌸", "text": "Fleur"},
            {"value": "pomme", "label": "🍎", "text": "Pomme"}
        ]
    },
    {
        "titre": "Le Robot Jardinier",
        "texte": "Un petit robot adore les fleurs. Il arrose les plantes avec son arrosoir magique. Soudain, une rose se met à chanter !",
        "question": "Qu'est-ce qui chante ?",
        "reponse": "rose",
        "options": [
            {"value": "rose", "label": "🌹", "text": "Rose"},
            {"value": "robot", "label": "🤖", "text": "Robot"},
            {"value": "tuyau", "label": "🚿", "text": "Tuyau"}
        ]
    },
    {
        "titre": "La Lune et le Hibou",
        "texte": "La lune brille dans le ciel noir. Le hibou ouvre ses grands yeux et dit 'Hou hou !'. Il cherche une souris pour son dîner.",
        "question": "Que cherche le hibou ?",
        "reponse": "souris",
        "options": [
            {"value": "souris", "label": "🐭", "text": "Souris"},
            {"value": "lune", "label": "🌙", "text": "Lune"},
            {"value": "etoile", "label": "⭐", "text": "Étoile"}
        ]
    },
    {
        "titre": "Le Poisson Marcheur",
        "texte": "Un poisson rouge rêve de marcher. Il met des bottes jaunes et sort de l'eau. 'Oh ! C'est difficile !' dit-il en tombant.",
        "question": "Que met le poisson ?",
        "reponse": "bottes",
        "options": [
            {"value": "bottes", "label": "👢", "text": "Bottes"},
            {"value": "chapeau", "label": "🎩", "text": "Chapeau"},
            {"value": "lunettes", "label": "👓", "text": "Lunettes"}
        ]
    },
    {
        "titre": "Le Chien Magicien",
        "texte": "Le chien Rex trouve un bâton magique. Il agite le bâton et hop ! Un os géant apparaît !",
        "question": "Qu'est-ce qui apparaît ?",
        "reponse": "os",
        "options": [
            {"value": "os", "label": "🦴", "text": "Os"},
            {"value": "chat", "label": "🐱", "text": "Chat"},
            {"value": "balle", "label": "🎾", "text": "Balle"}
        ]
    },
    {
        "titre": "La Grenouille Chanteuse",
        "texte": "Une grenouille veut chanter à l'opéra. Elle ouvre la bouche et fait 'Croâ Croâ'. Tout le monde applaudit !",
        "question": "Que fait la grenouille ?",
        "reponse": "chante",
        "options": [
            {"value": "chante", "label": "🎵", "text": "Chante"},
            {"value": "dort", "label": "💤", "text": "Dort"},
            {"value": "mange", "label": "🍔", "text": "Mange"}
        ]
    }
]

def get_story_exercise():
    """Une petite histoire avec une question simple"""
    story = random.choice(HISTOIRES)
    random.shuffle(story["options"])
    
    return {
        "type": "story",
        "question_audio": f"{story['titre']}. {story['texte']} ... {story['question']}",
        "question_visual": {
            "header": story["titre"],
            "text": story["texte"],
            "question": story["question"]
        },
        "options": story["options"],
        "correct_value": story["reponse"],
        "success_message": "Excellente écoute ! Tu as tout compris ! 👂"
    }

# ═══════════════════════════════════════════════════════════════════════════
# RADIO SUZI 🎙️
# ═══════════════════════════════════════════════════════════════════════════



# Structure des Émissions interactives
EMISSIONS = [
    {
        "id": "l_homme_suspect",
        "title": "L'inconnu dans la rue",
        "topic": "La Prudence",
        "host": "Mimi", 
        "host_avatar": "🐱",
        "host_image": "/static/img/cp/host_mimi.png",
        "voice_pitch": 1.4,
        "intro_script": "Salut ! Bienvenue dans l'émission de Mimi ! Aujourd'hui on va parler de la prudence dans la rue. J'ai entendu ça tout à l'heure... Écoutez bien !",
        "outro_script": "Mmmh... Je le trouve suspect cet homme ! C'est peut-être une technique de drague pour parler à la demoiselle... Tu vois le truc ? C'est louche ! 😹",
        "dialogue": [
            {"speaker": "Homme", "text": "Excusez-moi madame, je cherche la boulangerie.", "voice": "Google Français"},
            {"speaker": "Femme", "text": "C'est juste là, au coin de la rue.", "voice": "Microsoft Julie - French (France)"},
            {"speaker": "Homme", "text": "Ah merci ! Vous êtes très gentille. Vous habitez ici ?", "voice": "Google Français"}
        ],
        "questions": [
            {
                "time": "after", 
                "text": "Que cherche l'homme ?",
                "correct": "boulangerie",
                "options": [
                    {"value": "boulangerie", "label": "🥐", "text": "Boulangerie"},
                    {"value": "piscine", "label": "🏊", "text": "Piscine"},
                    {"value": "ecole", "label": "🏫", "text": "École"}
                ]
            }
        ]
    },
    {
        "id": "le_chat_perdu",
        "title": "Le chat perdu",
        "topic": "L'Entraide",
        "host": "Bono", 
        "host_avatar": "🐻",
        "host_image": "/static/img/cp/host_bono.png",
        "voice_pitch": 0.8,
        "intro_script": "Salut ! Bienvenue dans l'émission de Bono ! Aujourd'hui on va parler de l'entraide. J'ai croisé un petit garçon qui pleurait. C'est trop triste... Écoutez ça.",
        "outro_script": "Ouf ! Il a retrouvé son chat. J'ai eu peur ! Les chats ça court super vite, comme Mimi quand elle voit une souris ! HAHA ! 🐻",
        "dialogue": [
            {"speaker": "Garçon", "text": "Snif... J'ai perdu mon chat Mistigri...", "voice": "Google Français"},
            {"speaker": "Dami", "text": "Regarde ! Il est monté dans l'arbre !", "voice": "Microsoft Paul - French (France)"},
            {"speaker": "Garçon", "text": "Oh merci ! Viens ici Mistigri !", "voice": "Google Français"}
        ],
        "questions": [
             {
                "time": "after",
                "text": "Qui est perdu ?",
                "correct": "chat",
                "options": [
                    {"value": "chat", "label": "🐱", "text": "Le chat"},
                    {"value": "chien", "label": "🐶", "text": "Le chien"},
                    {"value": "ballon", "label": "⚽", "text": "Le ballon"}
                ]
            }
        ]
    }
]

def get_emissions_list():
    """Retourne la liste simplifiée des émissions pour le menu"""
    return [
        {
            "id": e["id"],
            "title": e["title"],
            "topic": e["topic"],
            "host": e["host"],
            "host_avatar": e["host_avatar"],
            "host_image": e.get("host_image")
        }
        for e in EMISSIONS
    ]

def get_emission_exercise(emission_id=None):
    """Génère une émission complète avec dialogue"""
    if emission_id:
        show = next((e for e in EMISSIONS if e["id"] == emission_id), None)
    else:
        show = random.choice(EMISSIONS)
        
    if not show:
        show = EMISSIONS[0] # Fallback

    question = show["questions"][0] 
    random.shuffle(question["options"])
    
    return {
        "type": "emission",
        "host_data": {
            "name": show["host"],
            "avatar": show["host_avatar"],
            "image": show.get("host_image"),
            "pitch": show["voice_pitch"]
        },
        "content": {
            "title": show["title"],
            "intro": show["intro_script"],
            "outro": show["outro_script"],
            "dialogue": show["dialogue"]
        },
        "question_visual": {
            "header": f"🎙️ {show['title']}",
            "sub": f"Présenté par {show['host']}",
            "text": "Écoute l'histoire...",
            "question": question["text"] 
        },
        "options": question["options"],
        "correct_value": question["correct"],
        "success_message": "Super ! Tu as bien suivi l'émission ! 🎧"
    }

# ═══════════════════════════════════════════════════════════════════════════
# MATHS CE1 - COMPTAGE 100
# ═══════════════════════════════════════════════════════════════════════════

def get_counting_100_exercise():
    """Compter de 1 à 100 (dizaines et unités)"""
    number = random.randint(10, 99)
    dizaines = number // 10
    unites = number % 10
    
    # Options incorrectes
    options = [number]
    while len(options) < 4:
        wrong = random.randint(10, 99)
        if wrong not in options:
            options.append(wrong)
    random.shuffle(options)
    
    return {
        "type": "counting_100",
        "question_audio": f"Quel est ce nombre ? Il y a {dizaines} dizaines et {unites} unités.",
        "question_visual": {
            "dizaines": dizaines,
            "unites": unites,
            "text": f"{dizaines} Dizaines + {unites} Unités"
        },
        "options": [
            {"value": val, "label": str(val), "image": None} for val in options
        ],
        "correct_value": number,
        "success_message": "Bravo ! Tu connais bien tes nombres ! 💯"
    }

# ═══════════════════════════════════════════════════════════════════════════
# MATHS CE1 - MULTIPLICATION
# ═══════════════════════════════════════════════════════════════════════════

def get_multiplication_exercise():
    """Tables de multiplication (2, 3, 4, 5, 10)"""
    table = random.choice([2, 3, 4, 5, 10])
    factor = random.randint(1, 10)
    result = table * factor
    
    # Options incorrectes
    options = [result]
    while len(options) < 4:
        # Generate plausible mistakes
        wrong = random.choice([
            result + table, 
            result - table, 
            result + 1, 
            result * 2,
            (table + 1) * factor
        ])
        if wrong > 0 and wrong not in options:
            options.append(wrong)
    random.shuffle(options)
    
    return {
        "type": "multiplication",
        "question_audio": f"Combien font {table} fois {factor} ?",
        "question_visual": {
            "left": table,
            "right": factor,
            "operator": "x"
        },
        "options": [
            {"value": val, "label": str(val), "image": None} for val in options
        ],
        "correct_value": result,
        "success_message": "Excellent ! Tu connais tes tables ! ✖️"
    }

# ═══════════════════════════════════════════════════════════════════════════
# MATHS CE1 - ADDITION 100
# ═══════════════════════════════════════════════════════════════════════════

def get_addition_100_exercise():
    """Addition posée ou mentale simple jusqu'à 100"""
    a = random.randint(10, 80)
    b = random.randint(1, 100 - a) # Restons sous 100 pour l'instant
    result = a + b
    
    options = [result]
    while len(options) < 4:
        wrong = result + random.choice([-10, -1, 1, 10, 5])
        if wrong > 0 and wrong not in options:
            options.append(wrong)
    random.shuffle(options)
    
    return {
        "type": "addition_100",
        "question_audio": f"Combien font {a} plus {b} ?",
        "question_visual": {
            "left": a,
            "right": b,
            "operator": "+"
        },
        "options": [
            {"value": val, "label": str(val), "image": None} for val in options
        ],
        "correct_value": result,
        "success_message": "Super calcul ! 🧮"
    }
