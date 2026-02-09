# intelligence/knowledge/svt.py
# Concepts SVT (Sciences de la Vie et de la Terre) - Primaire et Secondaire

SVT_CONCEPTS = {
    # ═══════════════════════════════════════════════════════════════════════════
    # BIOLOGIE - LE VIVANT
    # ═══════════════════════════════════════════════════════════════════════════
    "cellule": {
        "nom": "La Cellule",
        "symbole": "🔬",
        "categorie": "biologie",
        "keywords": ["cellule", "cellules", "noyau", "cytoplasme", "membrane", "organite"],
        "levels": {
            "decouverte": {
                "definition": "Une cellule, c'est comme une petite brique de LEGO qui forme les êtres vivants ! 🧱",
                "exemple": "Ton corps est fait de milliards de petites cellules, comme une maison est faite de briques.",
                "exercice": "Qu'est-ce qui est fait de cellules : une pierre ou un chat ?",
                "exercice_reponse": "Le chat (être vivant)",
                "astuce": "💡 Tout ce qui est vivant est fait de cellules !",
                "pourquoi": "Les cellules sont les plus petits éléments de vie.",
                "comment": "Avec un microscope, on peut voir les cellules."
            },
            "bases": {
                "definition": "La cellule est l'unité de base du vivant.\nParties : membrane, cytoplasme, noyau (chez eucaryotes)",
                "exemple": "Cellule animale : pas de paroi\nCellule végétale : paroi + chloroplastes",
                "exercice": "Quelle partie de la cellule contient l'ADN ?",
                "exercice_reponse": "Le noyau",
                "astuce": "💡 La membrane est l'enveloppe, le noyau est le centre de contrôle.",
                "pourquoi": "Chaque partie a un rôle précis pour le fonctionnement cellulaire.",
                "comment": "Observe au microscope : membrane visible, noyau souvent coloré."
            },
            "intermediaire": {
                "definition": "Organites : mitochondries (énergie), ribosomes (protéines), réticulum, Golgi\nDivision cellulaire : mitose (2 cellules identiques)",
                "exemple": "Mitochondrie = centrale électrique\nRibosome = usine à protéines",
                "exercice": "Quel organite produit l'ATP (énergie) ?",
                "exercice_reponse": "La mitochondrie",
                "astuce": "Mitose : 1 cellule → 2 cellules filles identiques",
                "pourquoi": "Chaque organite assure une fonction vitale.",
                "comment": "Mémorise : mito = énergie, ribo = protéines, chloro = photosynthèse"
            },
            "avance": {
                "definition": "Cycle cellulaire : interphase (G1, S, G2) + mitose (PMAT)\nRégulation par cyclines et CDK, points de contrôle",
                "exemple": "Phase S : réplication de l'ADN\nMétaphase : chromosomes alignés sur plaque équatoriale",
                "exercice": "Ordre des phases de la mitose ?",
                "exercice_reponse": "Prophase, Métaphase, Anaphase, Télophase (PMAT)",
                "astuce": "PMAT : Prophase (préparation), Métaphase (milieu), Anaphase (séparation), Télophase (deux)",
                "pourquoi": "La régulation du cycle prévient les divisions incontrôlées (cancer).",
                "comment": "Interphase = préparation, Mitose = division (4 phases)"
            }
        }
    },
    
    "respiration": {
        "nom": "La Respiration",
        "symbole": "💨",
        "categorie": "biologie",
        "keywords": ["respiration", "respirer", "poumons", "oxygène", "dioxyde", "CO2", "O2", "souffle"],
        "levels": {
            "decouverte": {
                "definition": "Respirer, c'est faire entrer de l'air dans notre corps pour vivre ! 💨",
                "exemple": "Inspire : l'air entre dans tes poumons 🫁\nExpire : l'air sort de tes poumons",
                "exercice": "Que prend-on dans l'air quand on respire ?",
                "exercice_reponse": "L'oxygène (O2)",
                "astuce": "💡 On inspire l'oxygène (bon) et on expire le CO2 (déchet)",
                "pourquoi": "L'oxygène donne de l'énergie à notre corps.",
                "comment": "Poumons = éponges qui absorbent l'oxygène de l'air."
            },
            "bases": {
                "definition": "La respiration apporte O2 aux cellules et évacue le CO2.\nTrajet : nez → trachée → bronches → alvéoles → sang",
                "exemple": "Alvéoles : petits sacs où le sang échange O2/CO2\nDiaphragme : muscle qui fait gonfler les poumons",
                "exercice": "Où se font les échanges gazeux ?",
                "exercice_reponse": "Dans les alvéoles pulmonaires",
                "astuce": "💡 Alvéoles = 300 millions de petits ballons dans les poumons !",
                "pourquoi": "Grande surface des alvéoles = échanges efficaces.",
                "comment": "L'oxygène passe dans le sang, le CO2 passe dans l'air."
            },
            "intermediaire": {
                "definition": "Respiration cellulaire : C6H12O6 + 6O2 → 6CO2 + 6H2O + énergie (ATP)\nSe passe dans les mitochondries",
                "exemple": "Glucose + oxygène → énergie + déchets (CO2, eau)",
                "exercice": "Où a lieu la respiration cellulaire ?",
                "exercice_reponse": "Dans les mitochondries",
                "astuce": "C'est l'inverse de la photosynthèse !",
                "pourquoi": "L'énergie du glucose est transférée à l'ATP, molécule universelle.",
                "comment": "Glucose oxydé = énergie libérée progressivement"
            },
            "avance": {
                "definition": "3 étapes : glycolyse (cytoplasme), cycle de Krebs (matrice), chaîne respiratoire (membrane interne)\nBilan : 1 glucose → ~36 ATP",
                "exemple": "Glycolyse : 2 ATP nets\nCREBS : 2 ATP\nChaîne respiratoire : ~32 ATP",
                "exercice": "Quel est le rôle du NAD+ dans la respiration ?",
                "exercice_reponse": "Transporteur d'électrons (réduit en NADH)",
                "astuce": "NAD+ et FAD transportent les électrons vers la chaîne respiratoire.",
                "pourquoi": "Le gradient H+ créé par la chaîne permet la synthèse d'ATP.",
                "comment": "Glycolyse → Krebs → Chaîne = dégradation progressive du glucose"
            }
        }
    },
    
    "photosynthese": {
        "nom": "La Photosynthèse",
        "symbole": "🌿",
        "categorie": "biologie",
        "keywords": ["photosynthèse", "photosynthese", "plante", "chlorophylle", "lumière", "glucose", "feuille"],
        "levels": {
            "decouverte": {
                "definition": "La photosynthèse, c'est quand les plantes fabriquent leur nourriture avec la lumière du soleil ! 🌞",
                "exemple": "La plante utilise : soleil ☀️ + eau 💧 + air → fabrique du sucre ! 🍬",
                "exercice": "De quoi les plantes ont-elles besoin pour vivre ?",
                "exercice_reponse": "Lumière, eau et air (CO2)",
                "astuce": "💡 Les feuilles sont vertes grâce à la chlorophylle qui capte la lumière !",
                "pourquoi": "Les plantes fabriquent leur propre nourriture, pas comme nous !",
                "comment": "Elles utilisent leurs feuilles comme des panneaux solaires."
            },
            "bases": {
                "definition": "Équation simplifiée : CO2 + eau + lumière → glucose + O2\nSe passe dans les chloroplastes des feuilles",
                "exemple": "6CO2 + 6H2O → C6H12O6 + 6O2",
                "exercice": "Quel gaz est produit par la photosynthèse ?",
                "exercice_reponse": "L'oxygène (O2)",
                "astuce": "💡 Photosynthèse = respiration à l'envers !",
                "pourquoi": "Les plantes produisent l'O2 que nous respirons.",
                "comment": "Chloroplastes = usines à glucose dans les cellules vertes"
            },
            "intermediaire": {
                "definition": "2 phases :\n• Phase claire (thylakoïdes) : énergie lumineuse → ATP, NADPH, O2\n• Phase sombre (stroma) : CO2 → glucose (cycle de Calvin)",
                "exemple": "Phase claire : H2O → O2 + H+ + e-\nCalvin : CO2 fixé par RuBisCO en molécules organiques",
                "exercice": "Où se déroule le cycle de Calvin ?",
                "exercice_reponse": "Dans le stroma du chloroplaste",
                "astuce": "Phase claire = capture énergie | Phase sombre = fixe le carbone",
                "pourquoi": "L'ATP et le NADPH de la phase claire servent à fixer le CO2.",
                "comment": "Thylakoïdes (claire) → ATP, NADPH → Stroma (Calvin) → glucose"
            },
            "avance": {
                "definition": "Phase claire : photosystèmes I et II, chaîne de transport d'électrons, photolyse de l'eau, chimiosmose\nCalvin : 3 tours = 1 G3P = 1/2 glucose",
                "exemple": "PSII : P680 → perte e- → chaîne → PSI : P700\nRuBisCO fixe CO2 sur RuBP (5C) → 2 PGA (3C)",
                "exercice": "Rôle de la RuBisCO ?",
                "exercice_reponse": "Enzyme qui fixe le CO2 sur le RuBP (carboxylase)",
                "astuce": "RuBisCO = enzyme la plus abondante sur Terre.",
                "pourquoi": "Comprendre la photosynthèse est clé pour l'écologie et l'agriculture.",
                "comment": "Flux d'électrons : H2O → PSII → chaîne → PSI → NADPH"
            }
        }
    },
    
    # ═══════════════════════════════════════════════════════════════════════════
    # ÉCOLOGIE
    # ═══════════════════════════════════════════════════════════════════════════
    "ecosysteme": {
        "nom": "L'Écosystème",
        "symbole": "🌍",
        "categorie": "ecologie",
        "keywords": ["écosystème", "ecosysteme", "environnement", "nature", "chaîne alimentaire", "biodiversité"],
        "levels": {
            "decouverte": {
                "definition": "Un écosystème, c'est une grande famille d'êtres vivants qui vivent ensemble ! 🌳🐿️🦉",
                "exemple": "La forêt : arbres 🌲 + animaux 🦌 + champignons 🍄 + sol",
                "exercice": "Cite 3 êtres vivants d'un écosystème marin.",
                "exercice_reponse": "Poisson, algue, crabe (exemples)",
                "astuce": "💡 Écosystème = vivants + leur maison (habitat)",
                "pourquoi": "Tous les êtres vivants ont besoin les uns des autres.",
                "comment": "Observe : qui mange qui ? Qui vit avec qui ?"
            },
            "bases": {
                "definition": "Écosystème = biotope (milieu) + biocénose (êtres vivants)\nChaîne alimentaire : producteur → consommateur → décomposeur",
                "exemple": "Herbe (producteur) → lapin (1er conso) → renard (2e conso) → bactéries (décomposeur)",
                "exercice": "Qu'est-ce qu'un producteur dans une chaîne alimentaire ?",
                "exercice_reponse": "Un être vivant qui fabrique sa nourriture (plante, algue)",
                "astuce": "💡 Les flèches indiquent 'est mangé par'",
                "pourquoi": "L'énergie circule des producteurs vers les consommateurs.",
                "comment": "Producteurs = végétaux, Consommateurs = animaux, Décomposeurs = bactéries/champignons"
            },
            "intermediaire": {
                "definition": "Réseau trophique : plusieurs chaînes entrecroisées\nPyramide écologique : biomasse diminue à chaque niveau\nCycles biogéochimiques : C, N, eau",
                "exemple": "Cycle du carbone : CO2 → photosynthèse → respiration → CO2\nPerte d'énergie : ~90% à chaque niveau",
                "exercice": "Pourquoi y a-t-il moins de prédateurs que de proies ?",
                "exercice_reponse": "Perte d'énergie à chaque niveau (≈90%)",
                "astuce": "Pyramide d'énergie toujours décroissante vers le haut.",
                "pourquoi": "Le transfert d'énergie est inefficace (chaleur perdue).",
                "comment": "Biomasse et énergie diminuent en montant dans la pyramide."
            },
            "avance": {
                "definition": "Dynamique des populations : croissance, régulation (K), interactions (prédation, symbiose, compétition)\nSuccession écologique : primaire et secondaire",
                "exemple": "Modèle proie-prédateur : Lotka-Volterra\nSuccession : sol nu → pionniers → climax",
                "exercice": "Différence entre succession primaire et secondaire ?",
                "exercice_reponse": "Primaire : milieu stérile. Secondaire : sol déjà formé (après perturbation)",
                "astuce": "K = capacité de charge de l'environnement.",
                "pourquoi": "Les écosystèmes évoluent vers un équilibre (climax).",
                "comment": "Analyse les facteurs limitants et les interactions entre espèces."
            }
        }
    },
    
    # ═══════════════════════════════════════════════════════════════════════════
    # GÉOLOGIE
    # ═══════════════════════════════════════════════════════════════════════════
    "tectonique": {
        "nom": "La Tectonique des Plaques",
        "symbole": "🌋",
        "categorie": "geologie",
        "keywords": ["tectonique", "plaques", "volcan", "séisme", "tremblement de terre", "continent", "dérive"],
        "levels": {
            "decouverte": {
                "definition": "La Terre est comme un puzzle géant dont les pièces bougent très lentement ! 🧩",
                "exemple": "L'Amérique et l'Afrique étaient collées il y a longtemps, puis elles se sont séparées !",
                "exercice": "Pourquoi y a-t-il des volcans et des tremblements de terre ?",
                "exercice_reponse": "Parce que la Terre bouge en dessous",
                "astuce": "💡 Les continents flottent sur une couche molle, comme des bateaux !",
                "pourquoi": "La Terre est vivante à l'intérieur, elle bouge.",
                "comment": "Regarde une carte : l'Amérique du Sud s'emboîte avec l'Afrique !"
            },
            "bases": {
                "definition": "La lithosphère (croûte + manteau supérieur) est découpée en plaques qui se déplacent sur l'asthénosphère.",
                "exemple": "Plaques : Afrique, Eurasie, Pacifique, Amérique...\nVitesse : quelques cm/an",
                "exercice": "Que se passe-t-il quand deux plaques se rencontrent ?",
                "exercice_reponse": "Volcans, séismes, montagnes",
                "astuce": "💡 Limites de plaques = zones à risques",
                "pourquoi": "Les frictions entre plaques créent séismes et volcans.",
                "comment": "Carte mondiale : volcans et séismes sur les limites de plaques."
            },
            "intermediaire": {
                "definition": "3 types de limites :\n• Divergence (dorsales) : plaques s'écartent\n• Convergence (subduction/collision)\n• Coulissage (failles transformantes)",
                "exemple": "Dorsale atlantique : divergence\nAndes : subduction océan/continent\nHimalaya : collision continent/continent",
                "exercice": "Type de limite entre la plaque Nazca et la plaque Sud-américaine ?",
                "exercice_reponse": "Convergence (subduction)",
                "astuce": "Divergence = croûte créée | Subduction = croûte détruite",
                "pourquoi": "Convection mantellique = moteur des mouvements.",
                "comment": "Identifie le type de croûte (océanique/continentale) pour déterminer l'interaction."
            },
            "avance": {
                "definition": "Moteur : convection mantellique + traction du slab + poussée à la dorsale\nPoints chauds : volcans intraplaques (Hawaï)\nPaléomagnétisme : preuve de l'expansion océanique",
                "exemple": "Bandes magnétiques symétriques de part et d'autre des dorsales\nÂge du plancher océanique augmente en s'éloignant de la dorsale",
                "exercice": "Comment le paléomagnétisme prouve-t-il l'expansion océanique ?",
                "exercice_reponse": "Inversions magnétiques symétriques de part et d'autre des dorsales",
                "astuce": "Points chauds = trace linéaire sur plaque mobile.",
                "pourquoi": "La convection mantellique est le moteur principal.",
                "comment": "Croisez les preuves : paléomagnétisme, GPS, forages."
            }
        }
    }
}
