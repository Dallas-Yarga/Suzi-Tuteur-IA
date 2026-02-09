# intelligence/management/commands/populate_college.py
"""
Commande Django pour peupler la base de données avec le programme scolaire
du collège au Burkina Faso (6ème à 3ème)
"""
from django.core.management.base import BaseCommand
from intelligence.models import Subject, SchoolLevel, Lesson


class Command(BaseCommand):
    help = "Peuple le curriculum du collège Burkina Faso (6ème-3ème)"

    def handle(self, *args, **options):
        self.stdout.write("Création du programme scolaire du collège...\n")
        
        # 1. Créer les niveaux scolaires
        levels = self.create_levels()
        
        # 2. Créer/récupérer les matières
        subjects = self.create_subjects()
        
        # 3. Créer les leçons par matière
        self.create_francais_lessons(subjects["Francais"], levels)
        self.create_maths_lessons(subjects["Mathematiques"], levels)
        self.create_svt_lessons(subjects["SVT"], levels)
        self.create_physique_lessons(subjects["Physique-Chimie"], levels)
        self.create_histoire_geo_lessons(subjects["Histoire-Geographie"], levels)
        self.create_anglais_lessons(subjects["Anglais"], levels)
        self.create_civique_lessons(subjects["Education Civique"], levels)
        
        self.stdout.write(self.style.SUCCESS("\nProgramme du collège créé avec succès !"))
        self.stdout.write(f"   - {SchoolLevel.objects.count()} niveaux")
        self.stdout.write(f"   - {Subject.objects.count()} matières")
        self.stdout.write(f"   - {Lesson.objects.count()} leçons")

    def create_levels(self):
        """Créer les niveaux du collège"""
        self.stdout.write("  Création des niveaux...")
        levels_data = [
            ("6ème", "college", 7),
            ("5ème", "college", 8),
            ("4ème", "college", 9),
            ("3ème", "college", 10),
        ]
        
        levels = {}
        for name, cycle, order in levels_data:
            level, created = SchoolLevel.objects.get_or_create(
                name=name,
                defaults={"cycle": cycle, "order": order}
            )
            levels[name] = level
            status = "créé" if created else "existant"
            self.stdout.write(f"    {name} {status}")
        
        return levels

    def create_subjects(self):
        """Créer/récupérer les matières scolaires"""
        self.stdout.write("  Création des matières...")
        subjects_data = [
            ("Francais", "📝", "#EC4899", 1),
            ("Mathematiques", "🔢", "#3B82F6", 2),
            ("SVT", "🌱", "#10B981", 3),
            ("Physique-Chimie", "⚗️", "#8B5CF6", 4),
            ("Histoire-Geographie", "🌍", "#F59E0B", 5),
            ("Anglais", "🇬🇧", "#EF4444", 6),
            ("Education Civique", "⚖️", "#6366F1", 7),
        ]
        
        subjects = {}
        for name, icon, color, order in subjects_data:
            subject, created = Subject.objects.get_or_create(
                name=name,
                defaults={"icon": icon, "color": color, "order": order}
            )
            subjects[name] = subject
            status = "créé" if created else "existant"
            self.stdout.write(f"    {icon} {name} {status}")
        
        return subjects

    def create_lesson(self, subject, level, chapter, title, explanation, order=0):
        """Helper pour créer une leçon"""
        lesson, created = Lesson.objects.get_or_create(
            subject=subject,
            level=level,
            title=title,
            defaults={
                "chapter": chapter,
                "explanation": explanation,
                "order": order
            }
        )
        return lesson, created

    # ==================== FRANÇAIS ====================
    def create_francais_lessons(self, subject, levels):
        """Créer les leçons de Français pour le collège"""
        self.stdout.write("  📝 Création des leçons de Français...")
        
        lessons_6eme = [
            ("Grammaire", "Les classes grammaticales", "Les mots sont classés en catégories : noms, verbes, adjectifs, adverbes, pronoms, déterminants, prépositions, conjonctions."),
            ("Grammaire", "Le sujet et le verbe", "Le sujet fait l'action du verbe. Pour le trouver, on pose la question 'Qui est-ce qui ?' devant le verbe."),
            ("Grammaire", "Le complément d'objet direct (COD)", "Le COD complète le verbe sans préposition. On le trouve en posant 'Quoi ?' ou 'Qui ?' après le verbe."),
            ("Grammaire", "Le complément d'objet indirect (COI)", "Le COI est relié au verbe par une préposition (à, de). On pose 'À qui ?', 'De quoi ?' après le verbe."),
            ("Conjugaison", "Le présent de l'indicatif", "Le présent exprime une action qui se déroule maintenant ou une vérité générale."),
            ("Conjugaison", "L'imparfait de l'indicatif", "L'imparfait exprime une action passée qui dure ou une habitude. Terminaisons : -ais, -ais, -ait, -ions, -iez, -aient."),
            ("Conjugaison", "Le passé simple", "Le passé simple exprime une action passée ponctuelle. C'est le temps du récit."),
            ("Orthographe", "Les homophones grammaticaux", "a/à, et/est, on/ont, son/sont, ou/où... Ces mots se prononcent pareil mais s'écrivent différemment."),
            ("Lecture", "Le texte narratif", "Un texte narratif raconte une histoire avec un début, un développement et une fin."),
            ("Expression", "La rédaction d'un récit", "Un récit contient : une situation initiale, un élément perturbateur, des péripéties, un dénouement."),
        ]
        
        lessons_5eme = [
            ("Grammaire", "Les compléments circonstanciels", "CC de temps (quand ?), de lieu (où ?), de manière (comment ?), de cause (pourquoi ?)."),
            ("Grammaire", "L'attribut du sujet", "L'attribut donne une qualité au sujet via un verbe d'état (être, paraître, sembler, devenir)."),
            ("Grammaire", "La proposition subordonnée relative", "Introduite par un pronom relatif (qui, que, dont, où), elle complète un nom appelé antécédent."),
            ("Conjugaison", "Le passé composé", "Formé avec l'auxiliaire être ou avoir + participe passé. Il exprime une action passée achevée."),
            ("Conjugaison", "Le plus-que-parfait", "Auxiliaire à l'imparfait + participe passé. Il exprime une action antérieure à une autre action passée."),
            ("Conjugaison", "Le futur simple", "Il exprime une action à venir. Terminaisons : -rai, -ras, -ra, -rons, -rez, -ront."),
            ("Orthographe", "L'accord du participe passé", "Avec être : accord avec le sujet. Avec avoir : accord avec le COD placé avant."),
            ("Lecture", "Le texte descriptif", "Un texte descriptif présente un lieu, un personnage ou un objet avec des détails précis."),
            ("Expression", "Le portrait", "Décrire un personnage : aspect physique, caractère, vêtements, manières."),
            ("Littérature", "La poésie", "Étude des rimes, des vers, des strophes. Les figures de style : comparaison, métaphore."),
        ]
        
        lessons_4eme = [
            ("Grammaire", "La voix active et passive", "Voix active : le sujet fait l'action. Voix passive : le sujet subit l'action."),
            ("Grammaire", "La proposition subordonnée conjonctive", "Introduite par 'que' ou une conjonction de subordination (quand, si, parce que, bien que)."),
            ("Grammaire", "L'épithète et l'apposition", "L'épithète est un adjectif qui qualifie un nom. L'apposition est séparée du nom par une virgule."),
            ("Conjugaison", "Le conditionnel présent", "Radical du futur + terminaisons de l'imparfait. Exprime une condition, un souhait, la politesse."),
            ("Conjugaison", "Le subjonctif présent", "Mode de l'incertitude, du souhait, de l'obligation. Après : il faut que, je veux que, bien que..."),
            ("Orthographe", "Les accords complexes", "Accord de l'adjectif avec plusieurs noms, accord des adjectifs de couleur composés."),
            ("Lecture", "Le texte argumentatif", "Un texte argumentatif défend une thèse avec des arguments et des exemples."),
            ("Expression", "La lettre formelle", "Structure : en-tête, formule d'appel, corps de la lettre, formule de politesse, signature."),
            ("Littérature", "Le théâtre", "Étude des éléments : actes, scènes, didascalies, répliques, monologue, dialogue."),
            ("Expression", "Le résumé de texte", "Réduire un texte en gardant les idées essentielles. Reformuler avec ses propres mots."),
        ]
        
        lessons_3eme = [
            ("Grammaire", "La proposition subordonnée interrogative", "Introduite par si, ce que, qui... Elle pose une question indirecte."),
            ("Grammaire", "Le discours direct et indirect", "Discours direct : paroles citées. Discours indirect : paroles rapportées avec transformation."),
            ("Conjugaison", "La concordance des temps", "Le temps de la subordonnée dépend du temps de la principale."),
            ("Conjugaison", "Le subjonctif passé", "Auxiliaire au subjonctif présent + participe passé."),
            ("Orthographe", "Les règles d'orthographe avancées", "Exceptions, mots invariables, accords particuliers."),
            ("Lecture", "L'analyse de texte littéraire", "Identifier thème, registre, procédés stylistiques, intention de l'auteur."),
            ("Expression", "La dissertation", "Introduction (amorce, problématique, annonce du plan), développement, conclusion."),
            ("Expression", "Le compte-rendu", "Rendre compte objectivement d'un événement, d'une lecture ou d'une réunion."),
            ("Littérature", "Les auteurs africains", "Étude d'œuvres d'auteurs africains francophones : Kourouma, Bâ, Sembène..."),
            ("Préparation BEPC", "Méthodologie de l'épreuve de Français", "Dictée, questions de compréhension, rédaction : techniques et conseils."),
        ]
        
        for order, (chap, title, expl) in enumerate(lessons_6eme, 1):
            self.create_lesson(subject, levels["6ème"], chap, title, expl, order)
        for order, (chap, title, expl) in enumerate(lessons_5eme, 1):
            self.create_lesson(subject, levels["5ème"], chap, title, expl, order)
        for order, (chap, title, expl) in enumerate(lessons_4eme, 1):
            self.create_lesson(subject, levels["4ème"], chap, title, expl, order)
        for order, (chap, title, expl) in enumerate(lessons_3eme, 1):
            self.create_lesson(subject, levels["3ème"], chap, title, expl, order)

    # ==================== MATHÉMATIQUES ====================
    def create_maths_lessons(self, subject, levels):
        """Créer les leçons de Mathématiques pour le collège"""
        self.stdout.write("  🔢 Création des leçons de Mathématiques...")
        
        lessons_6eme = [
            ("Nombres", "Les nombres entiers naturels", "Les nombres entiers naturels sont 0, 1, 2, 3... On peut les comparer, les ranger et effectuer des opérations."),
            ("Nombres", "Les nombres décimaux", "Un nombre décimal a une partie entière et une partie décimale séparées par une virgule."),
            ("Nombres", "Les fractions", "Une fraction représente une partie d'un tout. Numérateur/Dénominateur."),
            ("Calcul", "L'addition et la soustraction", "Poser les opérations en alignant les chiffres selon leur position."),
            ("Calcul", "La multiplication", "Multiplier en colonnes. Propriété : a × b = b × a."),
            ("Calcul", "La division euclidienne", "Dividende = Diviseur × Quotient + Reste. Le reste est inférieur au diviseur."),
            ("Géométrie", "Les droites parallèles et perpendiculaires", "Parallèles : ne se croisent jamais. Perpendiculaires : forment un angle de 90°."),
            ("Géométrie", "Les triangles", "Triangle : 3 côtés, 3 angles. Somme des angles = 180°. Types : équilatéral, isocèle, rectangle."),
            ("Géométrie", "Le périmètre et l'aire", "Périmètre : longueur du contour. Aire : surface intérieure."),
            ("Géométrie", "La symétrie axiale", "Deux figures symétriques par rapport à un axe sont superposables par pliage."),
        ]
        
        lessons_5eme = [
            ("Nombres", "Les nombres relatifs", "Les nombres relatifs peuvent être positifs ou négatifs. Ils sont utilisés pour les températures, les altitudes..."),
            ("Nombres", "Les opérations sur les relatifs", "Règle des signes : (+)×(+)=+, (-)×(-)=+, (+)×(-)=-, (-)×(+)=-."),
            ("Nombres", "Les fractions - Opérations", "Additionner/soustraire : même dénominateur. Multiplier : numérateurs entre eux, dénominateurs entre eux."),
            ("Calcul", "Le calcul littéral", "Utiliser des lettres pour représenter des nombres. Réduire et développer des expressions."),
            ("Calcul", "Les équations du 1er degré", "Résoudre ax + b = c. Isoler x en effectuant les mêmes opérations des deux côtés."),
            ("Géométrie", "Les angles", "Angles complémentaires (90°), supplémentaires (180°), opposés par le sommet (égaux)."),
            ("Géométrie", "La symétrie centrale", "Deux points symétriques par rapport au centre sont équidistants du centre."),
            ("Géométrie", "Les quadrilatères", "Parallélogramme, losange, rectangle, carré : propriétés des côtés et diagonales."),
            ("Statistiques", "Tableaux et graphiques", "Lire et construire des tableaux, diagrammes en barres et circulaires."),
            ("Statistiques", "La moyenne", "Moyenne = Somme des valeurs / Nombre de valeurs."),
        ]
        
        lessons_4eme = [
            ("Nombres", "Les puissances", "a^n = a × a × ... × a (n fois). a^0 = 1, a^(-n) = 1/a^n."),
            ("Nombres", "Les racines carrées", "√a est le nombre positif dont le carré est a. √(a×b) = √a × √b."),
            ("Nombres", "PGCD et PPCM", "PGCD : plus grand diviseur commun. PPCM : plus petit multiple commun."),
            ("Algèbre", "Le développement", "Développer (a+b)(c+d) = ac + ad + bc + bd."),
            ("Algèbre", "La factorisation", "Mettre en facteur : ab + ac = a(b+c). Factoriser avec les identités remarquables."),
            ("Algèbre", "Les identités remarquables", "(a+b)² = a² + 2ab + b², (a-b)² = a² - 2ab + b², (a+b)(a-b) = a² - b²."),
            ("Géométrie", "Le théorème de Pythagore", "Dans un triangle rectangle, le carré de l'hypoténuse = somme des carrés des deux autres côtés."),
            ("Géométrie", "Le théorème de Thalès", "Si deux droites sont parallèles, elles découpent des segments proportionnels sur les sécantes."),
            ("Géométrie", "Le cercle et le disque", "Périmètre = 2πr, Aire = πr². Corde, diamètre, rayon, arc."),
            ("Géométrie", "Les translations", "Une translation déplace tous les points dans la même direction et de la même distance."),
        ]
        
        lessons_3eme = [
            ("Algèbre", "Les fonctions linéaires", "f(x) = ax. La courbe passe par l'origine. a est le coefficient directeur."),
            ("Algèbre", "Les fonctions affines", "f(x) = ax + b. b est l'ordonnée à l'origine."),
            ("Algèbre", "Les systèmes d'équations", "Résoudre deux équations à deux inconnues par substitution ou combinaison."),
            ("Algèbre", "Les inéquations", "Résoudre ax + b < c. Attention : multiplier par un négatif change le sens de l'inégalité."),
            ("Géométrie", "La trigonométrie", "Dans un triangle rectangle : sin = opposé/hypoténuse, cos = adjacent/hypoténuse, tan = opposé/adjacent."),
            ("Géométrie", "Les vecteurs", "Un vecteur a une direction, un sens et une norme. Translation de vecteur AB."),
            ("Géométrie", "Les rotations", "Une rotation transforme une figure autour d'un centre avec un angle donné."),
            ("Espace", "Les volumes", "Cube : a³. Pavé : L×l×h. Cylindre : πr²h. Cône : πr²h/3. Sphère : 4πr³/3."),
            ("Statistiques", "Médiane et étendue", "Médiane : valeur centrale. Étendue : max - min."),
            ("Probabilités", "Introduction aux probabilités", "Probabilité = Nombre de cas favorables / Nombre de cas possibles."),
        ]
        
        for order, (chap, title, expl) in enumerate(lessons_6eme, 1):
            self.create_lesson(subject, levels["6ème"], chap, title, expl, order)
        for order, (chap, title, expl) in enumerate(lessons_5eme, 1):
            self.create_lesson(subject, levels["5ème"], chap, title, expl, order)
        for order, (chap, title, expl) in enumerate(lessons_4eme, 1):
            self.create_lesson(subject, levels["4ème"], chap, title, expl, order)
        for order, (chap, title, expl) in enumerate(lessons_3eme, 1):
            self.create_lesson(subject, levels["3ème"], chap, title, expl, order)

    # ==================== SVT ====================
    def create_svt_lessons(self, subject, levels):
        """Créer les leçons de SVT pour le collège"""
        self.stdout.write("  🌱 Création des leçons de SVT...")
        
        lessons_6eme = [
            ("Êtres vivants", "Caractéristiques des êtres vivants", "Les êtres vivants naissent, se nourrissent, grandissent, se reproduisent et meurent."),
            ("Êtres vivants", "Classification des animaux", "Vertébrés (mammifères, oiseaux, reptiles, amphibiens, poissons) et invertébrés."),
            ("Végétaux", "Structure d'une plante", "Une plante comprend : racines, tige, feuilles, fleurs, fruits et graines."),
            ("Végétaux", "La germination", "La graine germe avec de l'eau, de la chaleur et de l'oxygène."),
            ("Nutrition", "Les chaînes alimentaires", "Producteurs → Consommateurs primaires → Consommateurs secondaires → Décomposeurs."),
            ("Environnement", "Les écosystèmes", "Un écosystème = milieu physique + êtres vivants + leurs interactions."),
        ]
        
        lessons_5eme = [
            ("Corps humain", "L'appareil digestif", "Bouche → œsophage → estomac → intestin grêle → gros intestin. Absorption des nutriments."),
            ("Corps humain", "La digestion", "Transformation mécanique et chimique des aliments en nutriments absorbables."),
            ("Corps humain", "L'appareil respiratoire", "L'air entre par le nez, passe par la trachée, les bronches, jusqu'aux alvéoles pulmonaires."),
            ("Végétaux", "La photosynthèse", "CO₂ + eau + lumière → glucose + O₂. Les plantes produisent leur propre nourriture."),
            ("Environnement", "La biodiversité", "Diversité des espèces, des gènes et des écosystèmes. Importance de la protection."),
            ("Reproduction", "Reproduction des plantes", "Reproduction sexuée (fleurs, graines) et asexuée (bouturage, marcottage)."),
        ]
        
        lessons_4eme = [
            ("Corps humain", "L'appareil circulatoire", "Le cœur pompe le sang. Artères, veines, capillaires. Circulation pulmonaire et générale."),
            ("Corps humain", "Le sang", "Plasma, globules rouges (O₂), globules blancs (défense), plaquettes (coagulation)."),
            ("Corps humain", "Le système nerveux", "Cerveau, moelle épinière, nerfs. Le réflexe : réponse automatique à un stimulus."),
            ("Géologie", "Structure de la Terre", "Croûte, manteau, noyau externe (liquide), noyau interne (solide)."),
            ("Géologie", "Les roches et minéraux", "Roches magmatiques, sédimentaires, métamorphiques."),
            ("Reproduction animale", "Reproduction des animaux", "Fécondation interne et externe. Développement direct et indirect."),
        ]
        
        lessons_3eme = [
            ("Corps humain", "La reproduction humaine", "Appareils reproducteurs masculin et féminin. Fécondation, grossesse, accouchement."),
            ("Santé", "Puberté et adolescence", "Transformations physiques et psychologiques. Hormones sexuelles."),
            ("Santé", "IST et VIH/SIDA", "Modes de transmission, prévention, importance du dépistage et du traitement."),
            ("Génétique", "L'ADN et les gènes", "L'ADN contient l'information génétique. Les gènes déterminent nos caractères."),
            ("Géologie", "Volcans et séismes", "Les volcans libèrent magma et gaz. Les séismes sont des vibrations du sol."),
            ("Environnement", "Développement durable", "Concilier développement économique, protection de l'environnement et progrès social."),
        ]
        
        for order, (chap, title, expl) in enumerate(lessons_6eme, 1):
            self.create_lesson(subject, levels["6ème"], chap, title, expl, order)
        for order, (chap, title, expl) in enumerate(lessons_5eme, 1):
            self.create_lesson(subject, levels["5ème"], chap, title, expl, order)
        for order, (chap, title, expl) in enumerate(lessons_4eme, 1):
            self.create_lesson(subject, levels["4ème"], chap, title, expl, order)
        for order, (chap, title, expl) in enumerate(lessons_3eme, 1):
            self.create_lesson(subject, levels["3ème"], chap, title, expl, order)

    # ==================== PHYSIQUE-CHIMIE ====================
    def create_physique_lessons(self, subject, levels):
        """Créer les leçons de Physique-Chimie pour le collège"""
        self.stdout.write("  ⚗️ Création des leçons de Physique-Chimie...")
        
        lessons_6eme = [
            ("Mesures", "Les unités de mesure", "Longueur (mètre), masse (kilogramme), temps (seconde), volume (litre)."),
            ("Matière", "Les états de la matière", "Solide (forme propre), liquide (forme du récipient), gaz (occupe tout l'espace)."),
            ("Matière", "Les changements d'état", "Fusion, solidification, vaporisation, condensation, sublimation."),
            ("Matière", "Corps pur et mélange", "Corps pur : une seule substance. Mélange : plusieurs substances."),
            ("Matière", "L'eau dans notre environnement", "Cycle de l'eau. États de l'eau dans la nature. Importance de l'eau."),
        ]
        
        lessons_5eme = [
            ("Chimie", "Mélanges homogènes et hétérogènes", "Homogène : on ne distingue pas les constituants. Hétérogène : on les distingue."),
            ("Chimie", "Séparation des mélanges", "Filtration, décantation, évaporation, distillation."),
            ("Chimie", "L'air", "Composition : 78% azote, 21% oxygène, 1% autres gaz. Propriétés de l'air."),
            ("Physique", "La lumière", "La lumière se propage en ligne droite. Ombres propre et portée."),
            ("Électricité", "Le circuit électrique", "Générateur, récepteur, interrupteur, fils. Circuit en série et en dérivation."),
        ]
        
        lessons_4eme = [
            ("Chimie", "La combustion", "Combustion = Combustible + Comburant (O₂). Produits : CO₂ et H₂O."),
            ("Chimie", "Atomes et molécules", "La matière est constituée d'atomes. Une molécule est un assemblage d'atomes."),
            ("Électricité", "Le courant électrique", "Le courant est un déplacement d'électrons. Intensité (Ampères), Tension (Volts)."),
            ("Électricité", "La loi d'Ohm", "U = R × I. La tension est proportionnelle à l'intensité."),
            ("Optique", "Les lentilles", "Lentille convergente : concentre la lumière. Lentille divergente : disperse la lumière."),
            ("Physique", "Masse volumique", "ρ = m/V. La masse volumique permet d'identifier une substance."),
        ]
        
        lessons_3eme = [
            ("Chimie", "Les réactions chimiques", "Réactifs → Produits. Conservation de la masse. Équilibrage d'équations."),
            ("Chimie", "Acides et bases", "Acide : pH < 7. Base : pH > 7. Neutre : pH = 7. Réaction acide-base."),
            ("Chimie", "Les ions", "Cation : ion positif (perd des électrons). Anion : ion négatif (gagne des électrons)."),
            ("Électricité", "Énergie électrique", "E = P × t. Puissance (Watts), Énergie (Joules ou kWh)."),
            ("Mécanique", "Les forces", "Force : action mécanique. Poids P = m × g. Représentation vectorielle."),
            ("Mécanique", "Mouvement et vitesse", "Vitesse = Distance / Temps. Mouvement uniforme, accéléré, décéléré."),
        ]
        
        for order, (chap, title, expl) in enumerate(lessons_6eme, 1):
            self.create_lesson(subject, levels["6ème"], chap, title, expl, order)
        for order, (chap, title, expl) in enumerate(lessons_5eme, 1):
            self.create_lesson(subject, levels["5ème"], chap, title, expl, order)
        for order, (chap, title, expl) in enumerate(lessons_4eme, 1):
            self.create_lesson(subject, levels["4ème"], chap, title, expl, order)
        for order, (chap, title, expl) in enumerate(lessons_3eme, 1):
            self.create_lesson(subject, levels["3ème"], chap, title, expl, order)

    # ==================== HISTOIRE-GÉO ====================
    def create_histoire_geo_lessons(self, subject, levels):
        """Créer les leçons d'Histoire-Géographie pour le collège"""
        self.stdout.write("  🌍 Création des leçons d'Histoire-Géographie...")
        
        lessons_6eme = [
            ("Histoire", "La préhistoire", "Paléolithique (pierre taillée) et Néolithique (pierre polie). Invention de l'agriculture."),
            ("Histoire", "L'Égypte antique", "Civilisation du Nil. Pharaons, pyramides, hiéroglyphes. Croyances égyptiennes."),
            ("Histoire", "La Grèce antique", "Cités grecques, démocratie athénienne, mythologie, Jeux olympiques."),
            ("Histoire", "Rome antique", "République puis Empire. Conquêtes, vie quotidienne, chute de Rome."),
            ("Géographie", "Se repérer sur Terre", "Globe, planisphère. Méridiens, parallèles. Latitude, longitude."),
            ("Géographie", "Les continents et océans", "6 continents, 5 océans. Situation et caractéristiques."),
        ]
        
        lessons_5eme = [
            ("Histoire", "Le Moyen Âge en Europe", "Féodalité, seigneurs et paysans, chevaliers. Cathédrales, croisades."),
            ("Histoire", "L'Empire du Ghana", "Premier grand empire ouest-africain. Commerce de l'or et du sel."),
            ("Histoire", "L'Empire du Mali", "Soundiata Keïta, Mansa Moussa. Tombouctou, centre de savoir."),
            ("Histoire", "L'Empire Songhaï", "Sonni Ali Ber, Askia Mohammed. Apogée et déclin."),
            ("Histoire", "Les royaumes mossi", "Organisation politique des Mossi. Le Mogho Naaba."),
            ("Géographie", "L'Afrique physique", "Relief, climat, végétation de l'Afrique. Grandes zones climatiques."),
        ]
        
        lessons_4eme = [
            ("Histoire", "Les grandes découvertes", "Christophe Colomb, Vasco de Gama. Conséquences des découvertes."),
            ("Histoire", "La traite négrière", "Commerce triangulaire. Esclavage en Amérique. Conséquences sur l'Afrique."),
            ("Histoire", "La Révolution française", "1789 : prise de la Bastille. Déclaration des droits de l'homme."),
            ("Histoire", "La Révolution industrielle", "Machines à vapeur, usines, exode rural. Changements sociaux."),
            ("Géographie", "Le Burkina Faso - Relief et climat", "Plateau central, plaines. Climat sahélien au nord, soudanien au sud."),
            ("Géographie", "Le Burkina Faso - Population", "Ethnies, langues, religions. Répartition de la population."),
        ]
        
        lessons_3eme = [
            ("Histoire", "La colonisation de l'Afrique", "Partage de l'Afrique à Berlin (1885). Résistances africaines."),
            ("Histoire", "Les deux guerres mondiales", "1914-1918 et 1939-1945. Causes, déroulement, conséquences."),
            ("Histoire", "Les indépendances africaines", "Mouvements de décolonisation. Indépendance du Burkina (1960)."),
            ("Histoire", "Le Burkina Faso contemporain", "De la Haute-Volta au Burkina Faso. Thomas Sankara. Histoire récente."),
            ("Géographie", "La mondialisation", "Échanges économiques, culturels. Inégalités Nord-Sud."),
            ("Géographie", "Les organisations internationales", "ONU, UA, CEDEAO. Rôle et fonctionnement."),
        ]
        
        for order, (chap, title, expl) in enumerate(lessons_6eme, 1):
            self.create_lesson(subject, levels["6ème"], chap, title, expl, order)
        for order, (chap, title, expl) in enumerate(lessons_5eme, 1):
            self.create_lesson(subject, levels["5ème"], chap, title, expl, order)
        for order, (chap, title, expl) in enumerate(lessons_4eme, 1):
            self.create_lesson(subject, levels["4ème"], chap, title, expl, order)
        for order, (chap, title, expl) in enumerate(lessons_3eme, 1):
            self.create_lesson(subject, levels["3ème"], chap, title, expl, order)

    # ==================== ANGLAIS ====================
    def create_anglais_lessons(self, subject, levels):
        """Créer les leçons d'Anglais pour le collège"""
        self.stdout.write("  🇬🇧 Création des leçons d'Anglais...")
        
        lessons_6eme = [
            ("Grammar", "Personal pronouns", "I, you, he, she, it, we, they. Subject and object pronouns."),
            ("Grammar", "The verb TO BE", "I am, you are, he/she/it is, we/they are. Questions and negatives."),
            ("Grammar", "Articles: a, an, the", "A/an = indefinite. The = definite. When to use each."),
            ("Vocabulary", "Greetings and introductions", "Hello, goodbye, my name is, nice to meet you, how are you?"),
            ("Vocabulary", "Numbers and colors", "1-100. Colors: red, blue, green, yellow, black, white."),
            ("Vocabulary", "Family members", "Mother, father, brother, sister, grandfather, grandmother."),
        ]
        
        lessons_5eme = [
            ("Grammar", "Present simple", "I play, he plays. For habits and facts. Frequency adverbs."),
            ("Grammar", "Present continuous", "I am playing. For actions happening now. -ing form."),
            ("Grammar", "Past simple (regular)", "I played, I worked. Regular verbs add -ed."),
            ("Grammar", "Past simple (irregular)", "I went, I saw, I ate. Common irregular verbs list."),
            ("Vocabulary", "Daily routines", "Wake up, have breakfast, go to school, do homework."),
            ("Vocabulary", "School subjects", "English, maths, science, history, geography, art."),
        ]
        
        lessons_4eme = [
            ("Grammar", "Future with WILL", "I will go. For predictions, promises, decisions."),
            ("Grammar", "Present perfect", "I have played. For past actions with present relevance."),
            ("Grammar", "Modal verbs: can, must", "Can = ability/permission. Must = obligation."),
            ("Grammar", "Comparative and superlative", "Bigger than, the biggest. More beautiful, the most beautiful."),
            ("Vocabulary", "Jobs and professions", "Doctor, teacher, farmer, engineer, nurse, driver."),
            ("Skills", "Writing a letter", "Dear..., I am writing to..., Yours sincerely/faithfully."),
        ]
        
        lessons_3eme = [
            ("Grammar", "Passive voice", "The book was written by... Subject receives the action."),
            ("Grammar", "Reported speech", "He said that he was tired. Changing direct to indirect speech."),
            ("Grammar", "Conditionals", "If I study, I will pass. If I studied, I would pass."),
            ("Grammar", "Modal verbs: should, could", "Should = advice. Could = possibility/polite request."),
            ("Skills", "Essay writing", "Introduction, body paragraphs, conclusion. Linking words."),
            ("BEPC Prep", "Exam techniques", "Reading comprehension, grammar exercises, composition tips."),
        ]
        
        for order, (chap, title, expl) in enumerate(lessons_6eme, 1):
            self.create_lesson(subject, levels["6ème"], chap, title, expl, order)
        for order, (chap, title, expl) in enumerate(lessons_5eme, 1):
            self.create_lesson(subject, levels["5ème"], chap, title, expl, order)
        for order, (chap, title, expl) in enumerate(lessons_4eme, 1):
            self.create_lesson(subject, levels["4ème"], chap, title, expl, order)
        for order, (chap, title, expl) in enumerate(lessons_3eme, 1):
            self.create_lesson(subject, levels["3ème"], chap, title, expl, order)

    # ==================== ÉDUCATION CIVIQUE ====================
    def create_civique_lessons(self, subject, levels):
        """Créer les leçons d'Éducation Civique pour le collège"""
        self.stdout.write("  ⚖️ Création des leçons d'Éducation Civique...")
        
        lessons_6eme = [
            ("Citoyenneté", "Les droits de l'enfant", "Convention des droits de l'enfant. Droit à l'éducation, santé, protection."),
            ("Citoyenneté", "Les droits de l'homme", "Déclaration universelle de 1948. Dignité, liberté, égalité."),
            ("Valeurs", "Le respect", "Respecter les autres, les différences, les règles. Tolérance."),
            ("Vie sociale", "La vie en communauté", "Règles de vie commune. Droits et devoirs."),
        ]
        
        lessons_5eme = [
            ("Institution", "La Constitution du Burkina", "Loi fondamentale. Organisation de l'État. Droits et devoirs des citoyens."),
            ("Institution", "Le Président de la République", "Chef de l'État. Élu au suffrage universel. Pouvoirs du Président."),
            ("Valeurs", "La solidarité", "Entraide, partage. Solidarité familiale et nationale."),
            ("Santé", "Lutte contre les drogues", "Dangers du tabac, alcool, drogues. Prévention et sensibilisation."),
        ]
        
        lessons_4eme = [
            ("Institution", "L'Assemblée Nationale", "Pouvoir législatif. Députés élus. Vote des lois."),
            ("Institution", "Le Gouvernement", "Premier Ministre, Ministres. Pouvoir exécutif."),
            ("Égalité", "Égalité homme-femme", "Droits égaux. Lutte contre les discriminations."),
            ("Protection", "Lutte contre les mariages forcés", "Droit au consentement. Protection des filles."),
        ]
        
        lessons_3eme = [
            ("International", "L'ONU", "Organisation des Nations Unies. Paix, sécurité, développement."),
            ("International", "L'Union Africaine", "Organisation panafricaine. Intégration, paix, développement de l'Afrique."),
            ("International", "La CEDEAO", "Communauté des États de l'Afrique de l'Ouest. Intégration régionale."),
            ("Démocratie", "La démocratie", "Pouvoir du peuple. Élections, droits civiques, participation citoyenne."),
        ]
        
        for order, (chap, title, expl) in enumerate(lessons_6eme, 1):
            self.create_lesson(subject, levels["6ème"], chap, title, expl, order)
        for order, (chap, title, expl) in enumerate(lessons_5eme, 1):
            self.create_lesson(subject, levels["5ème"], chap, title, expl, order)
        for order, (chap, title, expl) in enumerate(lessons_4eme, 1):
            self.create_lesson(subject, levels["4ème"], chap, title, expl, order)
        for order, (chap, title, expl) in enumerate(lessons_3eme, 1):
            self.create_lesson(subject, levels["3ème"], chap, title, expl, order)
