# intelligence/knowledge/francais.py
# Concepts de Français - Primaire et Secondaire

FRANCAIS_CONCEPTS = {
    # ═══════════════════════════════════════════════════════════════════════════
    # GRAMMAIRE
    # ═══════════════════════════════════════════════════════════════════════════
    "nom": {
        "nom": "Le Nom",
        "symbole": "N",
        "categorie": "grammaire",
        "keywords": ["nom", "noms", "substantif", "propre", "commun", "genre", "nombre"],
        "levels": {
            "decouverte": {
                "definition": "Un nom, c'est un mot qui dit comment s'appelle une chose, un animal ou une personne ! 🏷️",
                "exemple": "chat 🐱, maison 🏠, Julie, Paris, livre 📚",
                "exercice": "Trouve les noms : Le petit chien joue dans le jardin.",
                "exercice_reponse": "chien, jardin",
                "astuce": "💡 On peut mettre 'le', 'la' ou 'un', 'une' devant un nom !",
                "pourquoi": "Les noms servent à nommer tout ce qui existe.",
                "comment": "Demande-toi : est-ce que je peux le dessiner ou le montrer ?"
            },
            "bases": {
                "definition": "Le nom désigne une personne, un animal, une chose ou une idée.\n• Nom propre : majuscule (Marie, France)\n• Nom commun : minuscule (table, courage)",
                "exemple": "Communs : livre, liberté\nPropres : Paris, Molière",
                "exercice": "Classe ces noms : amour, Léon, ordinateur, Afrique, bonheur",
                "exercice_reponse": "Communs : amour, ordinateur, bonheur | Propres : Léon, Afrique",
                "astuce": "💡 Les noms propres prennent toujours une majuscule !",
                "pourquoi": "On distingue le général (commun) du particulier (propre).",
                "comment": "Majuscule = propre, minuscule = commun"
            },
            "intermediaire": {
                "definition": "Le nom varie en genre (m/f) et en nombre (s/p).\nNom abstrait : idée (courage)\nNom concret : perceptible (table)",
                "exemple": "Concrets : pierre, eau\nAbstraits : liberté, joie\nCollectifs : foule, troupeau",
                "exercice": "Genre et nombre de : les bibliothèques",
                "exercice_reponse": "Féminin pluriel",
                "astuce": "Nom collectif singulier peut désigner un groupe (le peuple vote).",
                "pourquoi": "Le genre et le nombre permettent les accords dans la phrase.",
                "comment": "Identifie le déterminant pour trouver genre et nombre."
            },
            "avance": {
                "definition": "Fonctions du GN : sujet, COD, COI, COS, attribut, complément du nom, apposition.",
                "exemple": "La lecture (sujet) enrichit l'esprit.\nJ'admire cet auteur (COD).",
                "exercice": "Fonction du GN 'de ma sœur' dans : Le livre de ma sœur est passionnant.",
                "exercice_reponse": "Complément du nom 'livre'",
                "astuce": "Pour trouver la fonction, pose les bonnes questions (qui, quoi, de quoi...)",
                "pourquoi": "La fonction détermine le rôle du mot dans la phrase.",
                "comment": "Analyse : nature (GN) puis fonction (sujet, COD, etc.)"
            }
        }
    },
    
    "verbe": {
        "nom": "Le Verbe",
        "symbole": "V",
        "categorie": "grammaire",
        "keywords": ["verbe", "conjugaison", "conjuguer", "temps", "présent", "passé", "futur", "imparfait", "infinitif"],
        "levels": {
            "decouverte": {
                "definition": "Le verbe, c'est le mot qui dit ce qu'on fait ou ce qui se passe ! 🏃",
                "exemple": "Je mange 🍽️, Il dort 😴, Elle chante 🎵",
                "exercice": "Trouve le verbe : Léo joue dans le parc.",
                "exercice_reponse": "joue",
                "astuce": "💡 Le verbe, c'est l'action ! Que fait-on ?",
                "pourquoi": "Le verbe est le cœur de la phrase.",
                "comment": "Demande : Qu'est-ce qu'il fait ? Que se passe-t-il ?"
            },
            "bases": {
                "definition": "Le verbe exprime une action ou un état.\nInfinitif : manger, finir, prendre\n3 groupes : -er, -ir, autres",
                "exemple": "1er groupe : chanter\n2e groupe : finir (finissons)\n3e groupe : partir, prendre",
                "exercice": "À quel groupe appartient 'grandir' ?",
                "exercice_reponse": "2e groupe (nous grandissons)",
                "astuce": "💡 2e groupe : -ir ET -issons au présent",
                "pourquoi": "Les groupes déterminent les terminaisons de conjugaison.",
                "comment": "Trouve l'infinitif, regarde la terminaison et le présent."
            },
            "intermediaire": {
                "definition": "Modes : indicatif, subjonctif, conditionnel, impératif\nTemps simples et composés (auxiliaire + participe)",
                "exemple": "Indicatif présent : je mange\nPassé composé : j'ai mangé\nSubjonctif : que je mange",
                "exercice": "Conjugue 'finir' au plus-que-parfait, 1ère personne pluriel",
                "exercice_reponse": "nous avions fini",
                "astuce": "Temps composé = auxiliaire (temps simple) + participe passé",
                "pourquoi": "Les modes expriment la certitude, le doute, l'ordre...",
                "comment": "Composé = auxiliaire conjugué + participe passé"
            },
            "avance": {
                "definition": "Valeurs des temps : présent d'énonciation, de vérité générale, narratif...\nConcordance des temps dans les subordonnées.",
                "exemple": "La Terre tourne (vérité générale)\nIl dit qu'il viendra (postériorité)\nSoudain, il surgit (présent narratif)",
                "exercice": "Valeur du présent : 'Deux et deux font quatre.'",
                "exercice_reponse": "Présent de vérité générale",
                "astuce": "Analyse le contexte pour identifier la valeur temporelle.",
                "pourquoi": "Un même temps peut avoir plusieurs valeurs selon le contexte.",
                "comment": "Identifie le contexte : narration, description, dialogue..."
            }
        }
    },
    
    "adjectif": {
        "nom": "L'Adjectif",
        "symbole": "Adj",
        "categorie": "grammaire",
        "keywords": ["adjectif", "adjectifs", "qualificatif", "épithète", "attribut", "qualifier"],
        "levels": {
            "decouverte": {
                "definition": "L'adjectif, c'est un mot qui dit comment est quelque chose ! 🎨",
                "exemple": "Un gros chat 🐱, Une belle fleur 🌸, Un livre intéressant 📖",
                "exercice": "Trouve l'adjectif : La petite fille porte une robe rouge.",
                "exercice_reponse": "petite, rouge",
                "astuce": "💡 L'adjectif répond à la question : Comment est-il/elle ?",
                "pourquoi": "Il décrit les choses, les personnes, les animaux.",
                "comment": "Il se met à côté du nom qu'il décrit."
            },
            "bases": {
                "definition": "L'adjectif qualificatif s'accorde en genre et en nombre avec le nom.",
                "exemple": "Un petit garçon → Une petite fille\nDes grands arbres → Des grandes maisons",
                "exercice": "Accorde : 'Les (beau) fleurs (parfumé)'",
                "exercice_reponse": "Les belles fleurs parfumées",
                "astuce": "💡 L'adjectif prend le genre et le nombre du nom !",
                "pourquoi": "L'accord montre le lien entre l'adjectif et le nom.",
                "comment": "Trouve le nom, regarde son genre et nombre, accorde."
            },
            "intermediaire": {
                "definition": "Fonctions : épithète (lié au nom), attribut (avec verbe d'état), apposé (détaché)",
                "exemple": "Épithète : un homme courageux\nAttribut : Cet homme est courageux\nApposé : Courageux, cet homme a agi",
                "exercice": "Fonction de 'fatigué' : Pierre semble fatigué.",
                "exercice_reponse": "Attribut du sujet 'Pierre' (verbe d'état 'semble')",
                "astuce": "Après être, paraître, sembler, devenir... → attribut",
                "pourquoi": "La fonction change selon la construction de la phrase.",
                "comment": "Repère le verbe : d'état → attribut, autre → épithète"
            },
            "avance": {
                "definition": "Degrés : comparatif (plus/moins/aussi), superlatif (le plus/le moins)\nAdjectifs relationnels vs qualificatifs",
                "exemple": "Marie est plus grande que Léo (comparatif)\nC'est le plus grand de la classe (superlatif)",
                "exercice": "Type de comparatif : 'Ce livre est moins intéressant que l'autre.'",
                "exercice_reponse": "Comparatif d'infériorité",
                "astuce": "Relationnel = pas de degré (présidentiel ≠ plus présidentiel)",
                "pourquoi": "Les degrés permettent de comparer et hiérarchiser.",
                "comment": "Identifie le mot introduisant la comparaison."
            }
        }
    },
    
    # ═══════════════════════════════════════════════════════════════════════════
    # CONJUGAISON
    # ═══════════════════════════════════════════════════════════════════════════
    "present": {
        "nom": "Le Présent",
        "symbole": "Prés",
        "categorie": "conjugaison",
        "keywords": ["présent", "present", "conjugaison présent", "aujourd'hui", "maintenant"],
        "levels": {
            "decouverte": {
                "definition": "Le présent, c'est maintenant ! Ce qui se passe en ce moment 🕐",
                "exemple": "Je mange mon goûter.\nIl fait beau aujourd'hui.",
                "exercice": "Conjugue 'chanter' au présent : Je ... une chanson.",
                "exercice_reponse": "chante",
                "astuce": "💡 1er groupe : je -e, tu -es, il -e, nous -ons, vous -ez, ils -ent",
                "pourquoi": "On utilise le présent pour parler de maintenant.",
                "comment": "Trouve le groupe du verbe, ajoute la terminaison."
            },
            "bases": {
                "definition": "Terminaisons 1er groupe : -e, -es, -e, -ons, -ez, -ent\n2e groupe : -is, -is, -it, -issons, -issez, -issent",
                "exemple": "Je parle, tu finis, il prend\nNous chantons, vous finissez, ils prennent",
                "exercice": "Conjugue 'finir' avec 'nous' au présent.",
                "exercice_reponse": "nous finissons",
                "astuce": "💡 avoir : ai, as, a, avons, avez, ont\nêtre : suis, es, est, sommes, êtes, sont",
                "pourquoi": "Chaque groupe a ses propres terminaisons.",
                "comment": "Radical + terminaison du groupe et de la personne"
            },
            "intermediaire": {
                "definition": "3e groupe : terminaisons variées (-s/-x, -s, -t/-d, -ons, -ez, -ent)",
                "exemple": "Je prends, tu veux, il peut\nJe vais, tu fais, il sait",
                "exercice": "Conjugue 'pouvoir' à toutes les personnes du singulier.",
                "exercice_reponse": "je peux, tu peux, il/elle peut",
                "astuce": "Mémorise les verbes irréguliers fréquents : aller, faire, pouvoir, vouloir, savoir",
                "pourquoi": "Le 3e groupe regroupe les verbes irréguliers anciens.",
                "comment": "Apprendre les radicaux irréguliers par cœur."
            },
            "avance": {
                "definition": "Valeurs du présent : énonciation, narration, vérité générale, habitude, futur proche",
                "exemple": "Je te dis la vérité (énonciation)\nSoudain, il surgit (narratif)\nL'eau bout à 100°C (vérité générale)",
                "exercice": "Valeur : 'Demain, je pars en voyage.'",
                "exercice_reponse": "Présent à valeur de futur proche",
                "astuce": "Le contexte (adverbes de temps) aide à identifier la valeur.",
                "pourquoi": "Le présent peut exprimer des réalités temporelles diverses.",
                "comment": "Analyse les indicateurs temporels et le type de texte."
            }
        }
    },
    
    # ═══════════════════════════════════════════════════════════════════════════
    # ORTHOGRAPHE
    # ═══════════════════════════════════════════════════════════════════════════
    "accord": {
        "nom": "Les Accords",
        "symbole": "Acc",
        "categorie": "orthographe",
        "keywords": ["accord", "accords", "accorder", "pluriel", "féminin", "masculin", "singulier"],
        "levels": {
            "decouverte": {
                "definition": "L'accord, c'est quand les mots s'habillent pareil ! 👗",
                "exemple": "Un petit chat → Des petits chats (on ajoute des 's' partout !)",
                "exercice": "Accorde : Un (grand) chien → Des (grand) chiens",
                "exercice_reponse": "Des grands chiens",
                "astuce": "💡 Pluriel = on ajoute souvent un 's'",
                "pourquoi": "Les mots qui vont ensemble doivent s'accorder.",
                "comment": "Regarde si c'est un ou plusieurs, puis accorde."
            },
            "bases": {
                "definition": "L'adjectif s'accorde avec le nom en genre et en nombre.\nLe verbe s'accorde avec le sujet.",
                "exemple": "Les filles sont gentilles (f. pluriel)\nLe garçon chante (il → 3e pers. sing.)",
                "exercice": "Accorde : 'Les (beau) histoires nous (passionner)'",
                "exercice_reponse": "Les belles histoires nous passionnent",
                "astuce": "💡 Trouve le sujet du verbe en posant 'Qui est-ce qui ?'",
                "pourquoi": "L'accord assure la cohérence de la phrase.",
                "comment": "1) Identifie le genre/nombre 2) Applique l'accord"
            },
            "intermediaire": {
                "definition": "Participe passé : \n• Avec être : accord avec le sujet\n• Avec avoir : accord avec le COD si placé avant",
                "exemple": "Elle est partie (sujet f.s.)\nLes fleurs que j'ai cueillies (COD avant)\nJ'ai cueilli des fleurs (COD après = pas d'accord)",
                "exercice": "Accorde : 'Les lettres qu'il a (écrit)'",
                "exercice_reponse": "écrites (COD 'qu'/lettres' est avant)",
                "astuce": "Avec avoir : COD avant → accord. COD après ou pas de COD → invariable.",
                "pourquoi": "Règle issue de l'évolution historique du français.",
                "comment": "1) Repère l'auxiliaire 2) Cherche le COD 3) Compare la position"
            },
            "avance": {
                "definition": "Cas particuliers : verbes pronominaux, verbes impersonnels, sujets multiples, accords de proximité",
                "exemple": "Elles se sont lavées (réfléchi → accord)\nElles se sont parlé (réciproque indirect → pas d'accord)",
                "exercice": "Accorde : 'Les efforts qu'il a (fallu) pour réussir'",
                "exercice_reponse": "fallu (verbe impersonnel → invariable)",
                "astuce": "Pronominaux : cherche si le pronom est COD ou COI.",
                "pourquoi": "Les règles varient selon la nature du verbe et du complément.",
                "comment": "Analyse la structure : se = COD ou COI ?"
            }
        }
    }
}
