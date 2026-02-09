# intelligence/management/commands/populate_curriculum.py
"""
Commande Django pour peupler la base de donnees avec le programme scolaire
du primaire au Burkina Faso (CP1 a CM2)
"""
from django.core.management.base import BaseCommand
from intelligence.models import Subject, SchoolLevel, Lesson


class Command(BaseCommand):
    help = "Peuple le curriculum du primaire Burkina Faso (CP1-CM2)"

    def handle(self, *args, **options):
        self.stdout.write("Creation du programme scolaire du primaire...\n")
        
        # 1. Creer les niveaux scolaires
        levels = self.create_levels()
        
        # 2. Creer les matieres
        subjects = self.create_subjects()
        
        # 3. Creer les lecons par matiere
        self.create_francais_lessons(subjects["Francais"], levels)
        self.create_maths_lessons(subjects["Mathematiques"], levels)
        self.create_histoire_geo_lessons(subjects["Histoire-Geographie"], levels)
        self.create_sciences_lessons(subjects["Sciences"], levels)
        self.create_civique_lessons(subjects["Education Civique"], levels)
        self.create_eps_lessons(subjects["EPS"], levels)
        self.create_arts_lessons(subjects["Education Artistique"], levels)
        
        self.stdout.write(self.style.SUCCESS("\nProgramme scolaire cree avec succes !"))
        self.stdout.write(f"   - {SchoolLevel.objects.count()} niveaux")
        self.stdout.write(f"   - {Subject.objects.count()} matieres")
        self.stdout.write(f"   - {Lesson.objects.count()} lecons")

    def create_levels(self):
        """Creer les niveaux du primaire"""
        self.stdout.write("  Creation des niveaux...")
        levels_data = [
            ("CP1", "primaire", 1),
            ("CP2", "primaire", 2),
            ("CE1", "primaire", 3),
            ("CE2", "primaire", 4),
            ("CM1", "primaire", 5),
            ("CM2", "primaire", 6),
        ]
        
        levels = {}
        for name, cycle, order in levels_data:
            level, created = SchoolLevel.objects.get_or_create(
                name=name,
                defaults={"cycle": cycle, "order": order}
            )
            levels[name] = level
            status = "cree" if created else "existant"
            self.stdout.write(f"    {name} {status}")
        
        return levels

    def create_subjects(self):
        """Creer les matieres scolaires"""
        self.stdout.write("  Creation des matieres...")
        subjects_data = [
            ("Francais", "📝", "#EC4899", 1),
            ("Mathematiques", "🔢", "#3B82F6", 2),
            ("Histoire-Geographie", "🌍", "#F59E0B", 3),
            ("Sciences", "🔬", "#10B981", 4),
            ("Education Civique", "⚖️", "#8B5CF6", 5),
            ("EPS", "⚽", "#EF4444", 6),
            ("Education Artistique", "🎨", "#F472B6", 7),
        ]
        
        subjects = {}
        for name, icon, color, order in subjects_data:
            subject, created = Subject.objects.get_or_create(
                name=name,
                defaults={"icon": icon, "color": color, "order": order}
            )
            subjects[name] = subject
            status = "cree" if created else "existant"
            self.stdout.write(f"    {icon} {name} {status}")
        
        return subjects

    def create_lesson(self, subject, level, chapter, title, explanation, order=0):
        """Helper pour creer une lecon"""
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

    def create_francais_lessons(self, subject, levels):
        """Creer les lecons de Francais"""
        self.stdout.write("  Creation des lecons de Francais...")
        
        lessons_data = {
            "CP1": [
                ("Lecture", "Les voyelles (a, e, i, o, u)", 
                 "Aujourd'hui, on va apprendre les voyelles ! Ce sont des lettres tres importantes : A, E, I, O, U. "
                 "Repete apres moi : Aaaa comme Avion, Eeee comme Elephant, Iiii comme Igloo, Oooo comme Orange, Uuuu comme Usine. "
                 "Les voyelles chantent ! On peut les dire longtemps sans fermer la bouche."),
                ("Lecture", "Les consonnes simples (m, p, t, l)", 
                 "Les consonnes sont les autres lettres de l'alphabet. Contrairement aux voyelles, on ne peut pas les chanter longtemps. "
                 "M comme Maman, P comme Papa, T comme Tata, L comme Lune. "
                 "Quand on met une consonne avec une voyelle, ca fait une syllabe : MA, PA, TA, LA !"),
                ("Grammaire", "La phrase simple", 
                 "Une phrase, c'est un groupe de mots qui a un sens. Elle commence par une MAJUSCULE et finit par un POINT. "
                 "Exemple : Papa mange. C'est une phrase ! Elle nous dit quelque chose de complet."),
                ("Vocabulaire", "Les membres de la famille", 
                 "La famille, ce sont les gens qui nous sont proches. Papa, Maman, les freres, les soeurs, les grands-parents. "
                 "Grand-pere et grand-mere sont les parents de papa ou maman. Oncle et tante sont les freres et soeurs de papa ou maman."),
            ],
            "CP2": [
                ("Lecture", "Les syllabes complexes (ou, on, an, in)", 
                 "Parfois, deux lettres ensemble font un seul son ! OU fait le son [u] comme dans LOUP. "
                 "ON fait le son [on] comme dans MAISON. AN fait le son [an] comme dans MAMAN. IN fait le son [in] comme dans LAPIN."),
                ("Grammaire", "Le nom et le verbe", 
                 "Le NOM designe une personne, un animal ou une chose. Exemples : fille, chien, table. "
                 "Le VERBE, c'est l'action, ce qu'on fait. Exemples : manger, courir, dormir. "
                 "Dans le chat dort, chat est le nom et dort est le verbe."),
                ("Conjugaison", "Le present des verbes du 1er groupe", 
                 "Les verbes en -ER sont du premier groupe. Pour les conjuguer au present : "
                 "Je chante, Tu chantes, Il/Elle chante, Nous chantons, Vous chantez, Ils/Elles chantent."),
                ("Orthographe", "Le feminin des noms", 
                 "Pour mettre un nom au feminin, on ajoute souvent un e a la fin. "
                 "Un ami devient Une amie. Un cousin devient Une cousine. Mais attention aux exceptions : Un frere devient Une soeur !"),
            ],
            "CE1": [
                ("Grammaire", "Le sujet et le verbe", 
                 "Dans une phrase, le SUJET c'est celui qui fait l'action. Le VERBE c'est l'action. "
                 "Pour trouver le sujet, pose la question Qui est-ce qui...? avant le verbe. "
                 "Exemple : Fatou mange une mangue. Qui est-ce qui mange ? Fatou ! Fatou est le sujet."),
                ("Conjugaison", "Le futur simple", 
                 "Le futur, c'est pour parler de ce qui va arriver plus tard. "
                 "Je chanterai, Tu chanteras, Il chantera, Nous chanterons, Vous chanterez, Ils chanteront. "
                 "Demain, je mangerai du to chez grand-mere !"),
                ("Orthographe", "Les accords en genre et nombre", 
                 "Le nom et l'adjectif doivent s'accorder ! Masculin ou feminin ? Singulier ou pluriel ? "
                 "Un grand garcon devient Une grande fille. Des grands garcons devient Des grandes filles."),
                ("Expression ecrite", "Ecrire une phrase descriptive", 
                 "Decrire, c'est dire comment est quelque chose ou quelqu'un. "
                 "Utilise des adjectifs : grand, petit, rouge, joli, vieux... "
                 "Exemple : Ma maison est grande. Elle a un toit rouge et une belle cour."),
            ],
            "CE2": [
                ("Grammaire", "Le COD et le COI", 
                 "Le COD (Complement d'Objet Direct) repond a la question quoi? ou qui? apres le verbe. "
                 "Le COI (Complement d'Objet Indirect) repond a a qui? ou de quoi?. "
                 "Exemple : Je donne un cadeau a Maman. Je donne quoi ? Un cadeau (COD). A qui ? A Maman (COI)."),
                ("Conjugaison", "L'imparfait", 
                 "L'imparfait sert a raconter des actions passees qui duraient ou se repetaient. "
                 "Je chantais, Tu chantais, Il chantait, Nous chantions, Vous chantiez, Ils chantaient. "
                 "Quand j'etais petit, je jouais au ballon tous les jours."),
                ("Vocabulaire", "Les synonymes et antonymes", 
                 "Les SYNONYMES sont des mots qui ont le meme sens : joli = beau, content = heureux. "
                 "Les ANTONYMES sont des mots contraires : grand different de petit, chaud different de froid, jour different de nuit."),
                ("Expression ecrite", "Le recit simple", 
                 "Un recit raconte une histoire avec un debut, un milieu et une fin. "
                 "Utilise des mots de liaison : D'abord, Ensuite, Puis, Enfin. "
                 "D'abord, je me suis reveille. Ensuite, j'ai mange. Puis je suis alle a l'ecole. Enfin, je suis rentre."),
            ],
            "CM1": [
                ("Grammaire", "Les propositions", 
                 "Une phrase peut avoir plusieurs propositions. La PRINCIPALE peut exister seule. "
                 "La SUBORDONNEE depend de la principale et commence souvent par que, qui, quand, si. "
                 "Exemple : Je pense que tu as raison. Je pense = principale, que tu as raison = subordonnee."),
                ("Conjugaison", "Le passe simple", 
                 "Le passe simple s'utilise a l'ecrit pour raconter des actions passees ponctuelles. "
                 "Je chantai, Tu chantas, Il chanta, Nous chantames, Vous chantates, Ils chanterent. "
                 "Soudain, le lion rugit et bondit sur sa proie."),
                ("Orthographe", "Les homophones grammaticaux", 
                 "Les homophones se prononcent pareil mais s'ecrivent differemment ! "
                 "a/a : Il a un velo (verbe avoir) vs Il va a l'ecole (preposition). "
                 "est/et : Elle est belle (verbe etre) vs Mon pere et ma mere (conjonction)."),
                ("Expression ecrite", "La description de personnage", 
                 "Pour decrire un personnage, parle de son physique (taille, visage, vetements) et de son caractere (gentil, courageux). "
                 "Utilise des comparaisons : Il etait grand comme un baobab, avec des yeux brillants comme des etoiles."),
            ],
            "CM2": [
                ("Grammaire", "L'analyse logique de la phrase", 
                 "Analyser une phrase, c'est identifier chaque mot et son role : Sujet, Verbe, COD, COI, CC (lieu, temps, maniere). "
                 "Exemple : Hier, Amadou a mange du riz a la maison. "
                 "Hier = CC temps, Amadou = sujet, a mange = verbe, du riz = COD, a la maison = CC lieu."),
                ("Conjugaison", "Le conditionnel et le subjonctif", 
                 "Le CONDITIONNEL exprime une condition : Si j'avais de l'argent, j'acheterais un velo. "
                 "Le SUBJONCTIF exprime un souhait ou un doute : Il faut que tu viennes. Je veux qu'il soit la."),
                ("Expression ecrite", "L'argumentation", 
                 "Argumenter, c'est donner son avis avec des raisons. "
                 "Structure : 1) Ton opinion, 2) Tes arguments (D'abord, Ensuite, Enfin), 3) Ta conclusion. "
                 "Je pense que l'ecole est importante. D'abord, elle nous apprend a lire. Ensuite, elle nous prepare a un metier."),
                ("Vocabulaire", "Les figures de style", 
                 "La COMPARAISON utilise comme : Il est fort comme un lion. "
                 "La METAPHORE ne dit pas comme : C'est un lion. "
                 "L'HYPERBOLE exagere : J'ai une faim de loup ! Il pleut des cordes !"),
            ],
        }
        
        count = 0
        for level_name, lessons in lessons_data.items():
            level = levels[level_name]
            for i, (chapter, title, explanation) in enumerate(lessons):
                _, created = self.create_lesson(subject, level, chapter, title, explanation, i)
                if created:
                    count += 1
        
        self.stdout.write(f"    {count} lecons creees")

    def create_maths_lessons(self, subject, levels):
        """Creer les lecons de Mathematiques"""
        self.stdout.write("  Creation des lecons de Mathematiques...")
        
        lessons_data = {
            "CP1": [
                ("Numeration", "Les nombres de 0 a 10", 
                 "Apprenons a compter ! 📊\n\n"
                 "Les **chiffres** de base sont : $0, 1, 2, 3, 4, 5, 6, 7, 8, 9$\n\n"
                 "Quand on met ces chiffres ensemble, on forme des **nombres** !\n\n"
                 "**Exercice** : Montre-moi 5 doigts ! ✋ Maintenant 3. Bravo !"),
                ("Numeration", "Les nombres de 10 a 20", 
                 "Apres 10, on continue avec les nombres a **deux chiffres** :\n\n"
                 "$$10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20$$\n\n"
                 "**Astuce** : $10 + 1 = 11$, $10 + 2 = 12$, $10 + 5 = 15$\n\n"
                 "Le nombre **vingt** s'ecrit $20$ !"),
                ("Operations", "L'addition", 
                 "**Additionner**, c'est mettre ensemble ! ➕\n\n"
                 "$$2 + 3 = 5$$\n\n"
                 "Si tu as 2 mangues 🥭🥭 et que je te donne 3 mangues 🥭🥭🥭, tu as $2 + 3 = 5$ mangues !\n\n"
                 "**Autres exemples** :\n"
                 "- $4 + 2 = 6$\n"
                 "- $3 + 5 = 8$\n"
                 "- $7 + 1 = 8$"),
                ("Geometrie", "Les formes simples", 
                 "Les **formes geometriques** sont partout autour de nous ! 📐\n\n"
                 "- **CARRE** : 4 cotes egaux ⬜\n"
                 "- **RECTANGLE** : 4 cotes (2 longs, 2 courts) 📦\n"
                 "- **TRIANGLE** : 3 cotes 🔺\n"
                 "- **CERCLE** : tout rond comme une roue de velo ! ⭕"),
            ],
            "CP2": [
                ("Numeration", "Les nombres jusqu'a 100", 
                 "Comptons par dizaines ! 🔢\n\n"
                 "$$10, 20, 30, 40, 50, 60, 70, 80, 90, 100$$\n\n"
                 "- Trente = $30$\n"
                 "- Cinquante = $50$\n"
                 "- Cent = $100$\n\n"
                 "**Decomposition** : $45 = 40 + 5$ (4 dizaines et 5 unites)"),
                ("Operations", "La soustraction", 
                 "**Soustraire**, c'est enlever ! ➖\n\n"
                 "$$5 - 2 = 3$$\n\n"
                 "Si tu as 5 bonbons 🍬🍬🍬🍬🍬 et que tu en manges 2, il te reste $5 - 2 = 3$ bonbons.\n\n"
                 "**Autres exemples** :\n"
                 "- $8 - 3 = 5$\n"
                 "- $10 - 4 = 6$\n"
                 "- $7 - 7 = 0$"),
                ("Mesures", "La monnaie (franc CFA)", 
                 "Au Burkina, on utilise le **Franc CFA** 💰\n\n"
                 "**Pieces** : $5F, 10F, 25F, 50F, 100F, 200F$\n\n"
                 "**Billets** : $500F, 1000F, 2000F, 5000F, 10000F$\n\n"
                 "**Calcul** : $100F + 100F = 200F$\n\n"
                 "$500F + 500F = 1000F$"),
                ("Problemes", "Problemes additifs", 
                 "**Probleme** : Maman achete 15 oranges le matin et 10 l'apres-midi. Combien d'oranges en tout ?\n\n"
                 "**Solution** :\n"
                 "$$15 + 10 = 25$$\n\n"
                 "✅ Maman a **25 oranges** en tout !"),
            ],
            "CE1": [
                ("Numeration", "Les nombres jusqu'a 1000", 
                 "Apres les centaines, voici les **milliers** ! 🎯\n\n"
                 "$$100, 200, 300, ... 900, 1000$$\n\n"
                 "**Decomposition de 345** :\n"
                 "$$345 = 300 + 40 + 5$$\n"
                 "$$345 = 3 \\times 100 + 4 \\times 10 + 5 \\times 1$$\n\n"
                 "On dit : **trois cent quarante-cinq**"),
                ("Operations", "La multiplication", 
                 "**Multiplier**, c'est additionner plusieurs fois le meme nombre ! ✖️\n\n"
                 "$$3 \\times 4 = 3 + 3 + 3 + 3 = 12$$\n\n"
                 "**Table de 2** :\n"
                 "- $2 \\times 1 = 2$\n"
                 "- $2 \\times 2 = 4$\n"
                 "- $2 \\times 3 = 6$\n"
                 "- $2 \\times 5 = 10$\n\n"
                 "**Astuce** : $5 \\times 6 = 6 \\times 5 = 30$"),
                ("Geometrie", "Les lignes et les angles", 
                 "📏 **Types de lignes** :\n\n"
                 "- **Droite** : ligne infinie →←\n"
                 "- **Segment** : ligne avec debut et fin [A——B]\n"
                 "- **Demi-droite** : un point et une direction [A→\n\n"
                 "📐 **L'angle droit** = $90°$ (comme le coin d'un livre)"),
                ("Mesures", "Les longueurs", 
                 "📏 **Unites de longueur** :\n\n"
                 "$$1 \\text{ m} = 100 \\text{ cm}$$\n\n"
                 "$$1 \\text{ km} = 1000 \\text{ m}$$\n\n"
                 "**Exemples** :\n"
                 "- Ta regle : $30$ cm\n"
                 "- Le tableau : environ $2$ m = $200$ cm\n"
                 "- Ouaga-Bobo : environ $360$ km"),
            ],
            "CE2": [
                ("Numeration", "Les nombres jusqu'a 10 000", 
                 "Les **grands nombres** ! 🔢\n\n"
                 "$$1000, 2000, 3000, ... 9000, 10000$$\n\n"
                 "**Decomposition de 4567** :\n"
                 "$$4567 = 4000 + 500 + 60 + 7$$\n\n"
                 "= 4 milliers + 5 centaines + 6 dizaines + 7 unites"),
                ("Operations", "La division", 
                 "**Diviser**, c'est partager en parts egales ! ➗\n\n"
                 "$$12 \\div 3 = 4$$\n\n"
                 "Si tu partages 12 bonbons entre 3 amis, chacun a **4 bonbons**.\n\n"
                 "**Relation multiplication-division** :\n"
                 "$$4 \\times 3 = 12 \\Rightarrow 12 \\div 3 = 4$$\n\n"
                 "La division est l'**inverse** de la multiplication !"),
                ("Geometrie", "Le perimetre", 
                 "Le **PERIMETRE** c'est le tour d'une figure 🔲\n\n"
                 "**Rectangle** :\n"
                 "$$P = 2 \\times (L + l)$$\n\n"
                 "ou $L$ = Longueur et $l$ = largeur\n\n"
                 "**Exemple** : Terrain de $10m \\times 5m$\n"
                 "$$P = 2 \\times (10 + 5) = 2 \\times 15 = 30 \\text{ m}$$"),
                ("Problemes", "Problemes de partage", 
                 "**Probleme** : Papa a 45 mangues a partager entre ses 5 enfants. Combien chacun ?\n\n"
                 "**Solution** :\n"
                 "$$45 \\div 5 = 9$$\n\n"
                 "✅ Chaque enfant recoit **9 mangues** !"),
            ],
            "CM1": [
                ("Numeration", "Les fractions", 
                 "Une **FRACTION** represente une partie d'un tout 🍕\n\n"
                 "$$\\frac{1}{2} = \\text{un demi}$$\n\n"
                 "$$\\frac{3}{4} = \\text{trois quarts}$$\n\n"
                 "**Structure** : $\\frac{\\text{numerateur}}{\\text{denominateur}}$\n\n"
                 "- **Numerateur** (en haut) : combien de parts on prend\n"
                 "- **Denominateur** (en bas) : en combien de parts on a coupe"),
                ("Operations", "Multiplication posee", 
                 "Pour multiplier de grands nombres, on **pose l'operation** 📝\n\n"
                 "**Exemple** : $24 \\times 15$\n\n"
                 "$$\\begin{align}\n"
                 "24 \\times 5 &= 120 \\\\\n"
                 "24 \\times 10 &= 240 \\\\\n"
                 "120 + 240 &= 360\n"
                 "\\end{align}$$\n\n"
                 "Donc : $24 \\times 15 = 360$"),
                ("Geometrie", "L'aire des figures", 
                 "L'**AIRE** c'est la surface d'une figure 📐\n\n"
                 "**Carre** :\n"
                 "$$A = c \\times c = c^2$$\n\n"
                 "**Rectangle** :\n"
                 "$$A = L \\times l$$\n\n"
                 "**Triangle** :\n"
                 "$$A = \\frac{b \\times h}{2}$$\n\n"
                 "**Exemple** : Rectangle $10m \\times 5m$\n"
                 "$$A = 10 \\times 5 = 50 \\text{ m}^2$$"),
                ("Mesures", "Les masses", 
                 "⚖️ **Unites de masse** :\n\n"
                 "$$1 \\text{ kg} = 1000 \\text{ g}$$\n\n"
                 "$$1 \\text{ tonne} = 1000 \\text{ kg}$$\n\n"
                 "**Exemples** :\n"
                 "- Mangue : environ $300$ g\n"
                 "- Sac de riz : $50$ kg\n"
                 "- Voiture : environ $1$ tonne"),
            ],
            "CM2": [
                ("Numeration", "Les nombres decimaux", 
                 "Les **DECIMAUX** ont une virgule ! 🔢\n\n"
                 "$$3,5 = 3 + 0,5 = 3 + \\frac{5}{10}$$\n\n"
                 "$$0,25 = \\frac{25}{100} = \\frac{1}{4}$$\n\n"
                 "**Exemple avec l'argent** :\n"
                 "$2500,50$ F = 2500 francs et 50 centimes"),
                ("Operations", "Division decimale", 
                 "On peut diviser et obtenir un **decimal** ➗\n\n"
                 "$$7 \\div 2 = 3,5$$\n\n"
                 "$$10 \\div 4 = 2,5$$\n\n"
                 "$$22 \\div 5 = 4,4$$\n\n"
                 "**Astuce** : Continue la division apres la virgule !"),
                ("Geometrie", "Les solides", 
                 "Les **SOLIDES** sont des figures en 3D 📦\n\n"
                 "**Cube** : 6 faces carrees\n"
                 "$$V = c^3$$\n\n"
                 "**Pave droit** : 6 faces rectangles\n"
                 "$$V = L \\times l \\times h$$\n\n"
                 "**Sphere** : comme un ballon ⚽\n"
                 "$$V = \\frac{4}{3} \\pi r^3$$"),
                ("Problemes", "Proportionnalite et pourcentages", 
                 "📊 **Proportionnalite** :\n\n"
                 "Si $3$ kg de riz coutent $1500$ F, combien coutent $5$ kg ?\n\n"
                 "**Solution** :\n"
                 "$$\\text{Prix unitaire} = \\frac{1500}{3} = 500 \\text{ F/kg}$$\n\n"
                 "$$\\text{Prix de 5 kg} = 5 \\times 500 = 2500 \\text{ F}$$\n\n"
                 "**Pourcentages** :\n"
                 "$$25\\% = \\frac{25}{100} = \\frac{1}{4} = 0,25$$"),
            ],
        }
        
        count = 0
        for level_name, lessons in lessons_data.items():
            level = levels[level_name]
            for i, (chapter, title, explanation) in enumerate(lessons):
                _, created = self.create_lesson(subject, level, chapter, title, explanation, i)
                if created:
                    count += 1
        
        self.stdout.write(f"    {count} lecons creees")

    def create_histoire_geo_lessons(self, subject, levels):
        """Creer les lecons d'Histoire-Geographie"""
        self.stdout.write("  Creation des lecons d'Histoire-Geographie...")
        
        lessons_data = {
            "CP1": [
                ("Geographie", "Mon village / Ma ville", 
                 "Ou habites-tu ? C'est ton village ou ta ville ! Il y a des maisons, des routes, parfois un marche. "
                 "Regarde autour de toi : l'ecole, la mosquee ou l'eglise, le dispensaire."),
                ("Geographie", "Les points cardinaux", 
                 "Le soleil se leve a l'EST et se couche a l'OUEST. Le NORD est devant toi quand le soleil se leve a ta droite. "
                 "Le SUD est derriere. N-S-E-O : Nord, Sud, Est, Ouest !"),
            ],
            "CE1": [
                ("Geographie", "Le Burkina Faso : situation", 
                 "Le Burkina Faso est un pays d'Afrique de l'Ouest. Sa capitale est OUAGADOUGOU (on dit Ouaga). "
                 "Nos voisins : Mali (nord), Niger (est), Benin, Togo, Ghana, Cote d'Ivoire (sud)."),
                ("Histoire", "Les symboles du Burkina", 
                 "Notre drapeau a 3 bandes : Rouge, Vert avec une etoile jaune au milieu. "
                 "Notre devise : Unite - Progres - Justice. Notre hymne : Une Seule Nuit (Ditanye)."),
            ],
            "CE2": [
                ("Geographie", "Les regions du Burkina", 
                 "Le Burkina a 13 regions. Les grandes villes : Ouagadougou, Bobo-Dioulasso (2eme ville), Koudougou, Ouahigouya, Banfora. "
                 "Chaque region a ses richesses : coton au sud-ouest, elevage au nord."),
                ("Histoire", "L'independance du Burkina", 
                 "Avant, le Burkina s'appelait Haute-Volta. Le 5 aout 1960, nous sommes devenus INDEPENDANTS ! "
                 "C'est Maurice Yameogo qui etait le premier president. En 1984, Thomas Sankara a change le nom en Burkina Faso = Pays des Hommes Integres."),
            ],
            "CM1": [
                ("Geographie", "Le relief et les fleuves", 
                 "Le Burkina est plat avec quelques collines. Les 3 grands fleuves : MOUHOUN (ex-Volta Noire), NAKAMBE (ex-Volta Blanche), NAZINON (ex-Volta Rouge). "
                 "Le climat est sahelien (sec au nord) et soudanien (plus humide au sud)."),
                ("Histoire", "Les royaumes Mossi", 
                 "Avant la colonisation, il y avait de puissants royaumes Mossi ! Le plus grand : le royaume de Ouagadougou avec le MOGHO NAABA (empereur). "
                 "Les royaumes Mossi ont resiste longtemps aux envahisseurs. Aujourd'hui encore, le Mogho Naaba a un role culturel important."),
            ],
            "CM2": [
                ("Histoire", "Thomas Sankara", 
                 "Thomas SANKARA (1949-1987) fut president de 1983 a 1987. Revolutionnaire, il a lutte contre la corruption. "
                 "Il a renomme le pays Burkina Faso, vaccine des millions d'enfants, plante 10 millions d'arbres. "
                 "Assassine le 15 octobre 1987, il reste un symbole pour toute l'Afrique."),
                ("Geographie", "L'economie du Burkina", 
                 "Le Burkina vit de l'AGRICULTURE (coton, cereales, karite), de l'ELEVAGE (bovins, caprins) et des MINES (or). "
                 "Le coton est lor blanc du Burkina. Beaucoup de Burkinabe travaillent aussi a l'etranger et envoient de l'argent."),
            ],
        }
        
        count = 0
        for level_name, lessons in lessons_data.items():
            if level_name in levels:
                level = levels[level_name]
                for i, (chapter, title, explanation) in enumerate(lessons):
                    _, created = self.create_lesson(subject, level, chapter, title, explanation, i)
                    if created:
                        count += 1
        
        self.stdout.write(f"    {count} lecons creees")

    def create_sciences_lessons(self, subject, levels):
        """Creer les lecons de Sciences"""
        self.stdout.write("  Creation des lecons de Sciences...")
        
        lessons_data = {
            "CP1": [
                ("Corps humain", "Les parties du corps", 
                 "Notre corps a une tete, un tronc, deux bras et deux jambes. "
                 "Sur la tete : les yeux pour voir, les oreilles pour entendre, le nez pour sentir, la bouche pour manger et parler."),
                ("Hygiene", "L'hygiene corporelle", 
                 "Pour etre en bonne sante, lave-toi chaque jour ! Lave tes mains avant de manger et apres les toilettes. "
                 "Brosse-toi les dents matin et soir. Garde tes ongles courts et propres."),
            ],
            "CE1": [
                ("Animaux", "Les animaux domestiques et sauvages", 
                 "Les animaux DOMESTIQUES vivent avec l'homme : poule, chevre, chien, chat, boeuf. "
                 "Les animaux SAUVAGES vivent libres : lion, elephant, singe, serpent, antilope."),
                ("Plantes", "Les parties de la plante", 
                 "Une plante a des RACINES (dans la terre, pour boire), une TIGE (pour tenir droit), des FEUILLES (pour respirer) et parfois des FLEURS et des FRUITS."),
            ],
            "CE2": [
                ("Corps humain", "La digestion", 
                 "Quand tu manges, la nourriture voyage ! Bouche, Oesophage, Estomac, Intestins. "
                 "L'estomac broie et melange. Les intestins absorbent les nutriments. Les dechets sortent aux toilettes."),
                ("Sante", "Le paludisme", 
                 "Le PALUDISME (malaria) est une maladie grave transmise par les moustiques. "
                 "Symptomes : fievre, maux de tete, fatigue. Prevention : dormir sous moustiquaire, eliminer les eaux stagnantes."),
            ],
            "CM1": [
                ("Matiere", "Les etats de l'eau", 
                 "L'eau existe sous 3 etats : LIQUIDE (dans le verre), SOLIDE (glace) et GAZ (vapeur). "
                 "Chauffee, l'eau s'evapore (devient gaz). Refroidie, elle gele (devient glace). A 0C, elle gele. A 100C, elle bout."),
                ("Environnement", "La protection de l'environnement", 
                 "Notre environnement souffre ! Deforestation, pollution, dechets plastiques. "
                 "Solutions : planter des arbres, ne pas jeter les dechets par terre, recycler, economiser l'eau."),
            ],
            "CM2": [
                ("Corps humain", "La respiration et la circulation", 
                 "On inspire l'oxygene (O2) et on expire le dioxyde de carbone (CO2). Les poumons echangent ces gaz. "
                 "Le COEUR pompe le sang dans tout le corps. Le sang transporte l'oxygene et les nutriments."),
                ("Technologie", "L'electricite", 
                 "L'electricite est une energie. Elle passe dans les fils conducteurs (cuivre). "
                 "Un circuit a une source (pile), des fils et un appareil (ampoule). Attention : l'electricite est dangereuse !"),
            ],
        }
        
        count = 0
        for level_name, lessons in lessons_data.items():
            if level_name in levels:
                level = levels[level_name]
                for i, (chapter, title, explanation) in enumerate(lessons):
                    _, created = self.create_lesson(subject, level, chapter, title, explanation, i)
                    if created:
                        count += 1
        
        self.stdout.write(f"    {count} lecons creees")

    def create_civique_lessons(self, subject, levels):
        """Creer les lecons d'Education Civique"""
        self.stdout.write("  Creation des lecons d'Education Civique...")
        
        lessons_data = {
            "CP1": [
                ("Vie scolaire", "Le reglement de l'ecole", 
                 "A l'ecole, on respecte les regles ! Arriver a l'heure, lever la main pour parler, ne pas bagarrer. "
                 "On respecte le maitre, les camarades et le materiel. L'ecole est notre deuxieme maison."),
            ],
            "CE1": [
                ("Vie en societe", "Le respect des autres", 
                 "Tout le monde merite le respect : grands et petits, garcons et filles, riches et pauvres. "
                 "Dis Bonjour, s'il vous plait, merci, pardon. Ne te moque pas des autres."),
            ],
            "CE2": [
                ("Droits de l'enfant", "Les droits fondamentaux", 
                 "Chaque enfant a des DROITS : aller a l'ecole, manger, etre soigne, etre protege. "
                 "Personne n'a le droit de te maltraiter. Tu as le droit de jouer et d'etre heureux."),
            ],
            "CM1": [
                ("Institutions", "Le gouvernement", 
                 "Le Burkina est une REPUBLIQUE. Le President dirige le pays. Les ministres l'aident. "
                 "L'Assemblee Nationale vote les lois. La Justice punit ceux qui ne respectent pas les lois."),
            ],
            "CM2": [
                ("Citoyennete", "Etre un bon citoyen", 
                 "Un bon citoyen respecte les lois, paie ses impots, vote aux elections. "
                 "Il aide les autres, protege l'environnement, refuse la corruption. Le Burkina compte sur toi !"),
            ],
        }
        
        count = 0
        for level_name, lessons in lessons_data.items():
            if level_name in levels:
                level = levels[level_name]
                for i, (chapter, title, explanation) in enumerate(lessons):
                    _, created = self.create_lesson(subject, level, chapter, title, explanation, i)
                    if created:
                        count += 1
        
        self.stdout.write(f"    {count} lecons creees")

    def create_eps_lessons(self, subject, levels):
        """Creer les lecons d'EPS"""
        self.stdout.write("  Creation des lecons d'EPS...")
        
        lessons_data = {
            "CP1": [
                ("Jeux", "Les jeux traditionnels", 
                 "Au Burkina, on a plein de jeux ! La marelle, la corde a sauter, le cache-cache. "
                 "Et aussi Warri (awele), un jeu de strategie avec des graines ! Jouer c'est s'amuser et apprendre."),
            ],
            "CE1": [
                ("Athletisme", "La course", 
                 "Courir c'est bon pour la sante ! Regarde devant toi, balance les bras, respire bien. "
                 "Course de vitesse : aller vite sur une courte distance. Course d'endurance : courir longtemps sans s'arreter."),
            ],
            "CE2": [
                ("Sports collectifs", "Le football", 
                 "Le football se joue a 11 contre 11. On utilise le pied pour faire entrer le ballon dans le but adverse. "
                 "Regles : pas de mains (sauf le gardien), respect de l'arbitre, fair-play."),
            ],
            "CM1": [
                ("Gymnastique", "La souplesse et l'equilibre", 
                 "Etire-toi lentement sans forcer. Touches tes orteils, fais le pont, garde l'equilibre sur un pied. "
                 "Echauffe-toi avant le sport et etire-toi apres pour eviter les blessures."),
            ],
            "CM2": [
                ("Hygiene sportive", "La sante par le sport", 
                 "Le sport garde le corps en forme. 30 minutes d'activite par jour c'est l'ideal ! "
                 "Bois de l'eau avant, pendant et apres. Mange equilibre. Dors assez (9-10h pour un enfant)."),
            ],
        }
        
        count = 0
        for level_name, lessons in lessons_data.items():
            if level_name in levels:
                level = levels[level_name]
                for i, (chapter, title, explanation) in enumerate(lessons):
                    _, created = self.create_lesson(subject, level, chapter, title, explanation, i)
                    if created:
                        count += 1
        
        self.stdout.write(f"    {count} lecons creees")

    def create_arts_lessons(self, subject, levels):
        """Creer les lecons d'Education Artistique"""
        self.stdout.write("  Creation des lecons d'Education Artistique...")
        
        lessons_data = {
            "CP1": [
                ("Dessin", "Le coloriage", 
                 "Colorier c'est remplir de couleur sans depasser ! Utilise des crayons de couleur ou des feutres. "
                 "Rouge comme la tomate, jaune comme le soleil, bleu comme le ciel, vert comme les arbres."),
            ],
            "CE1": [
                ("Chant", "L'hymne national", 
                 "Une Seule Nuit (Ditanye) est notre hymne national. Il parle de la lutte pour l'independance. "
                 "On le chante debout, la main sur le coeur, avec fierte et respect pour notre pays."),
            ],
            "CE2": [
                ("Travaux manuels", "Le tissage", 
                 "Le tissage est un art burkinabe ! Avec des fils colores, on cree des pagnes et des tissus magnifiques. "
                 "Le bogolan, le faso dan fani... Nos artisans sont talentueux !"),
            ],
            "CM1": [
                ("Arts plastiques", "Les couleurs primaires et secondaires", 
                 "Les 3 couleurs PRIMAIRES : Rouge, Bleu, Jaune. On ne peut pas les creer en melangeant. "
                 "Les couleurs SECONDAIRES : Rouge + Bleu = Violet. Bleu + Jaune = Vert. Rouge + Jaune = Orange."),
            ],
            "CM2": [
                ("Culture", "Les masques africains", 
                 "Les masques burkinabe sont celebres ! Chaque ethnie a ses masques : Mossi, Bobo, Bwa, Lobi... "
                 "Ils servent lors des ceremonies, funerailles, fetes. Ils representent des esprits ou des animaux."),
            ],
        }
        
        count = 0
        for level_name, lessons in lessons_data.items():
            if level_name in levels:
                level = levels[level_name]
                for i, (chapter, title, explanation) in enumerate(lessons):
                    _, created = self.create_lesson(subject, level, chapter, title, explanation, i)
                    if created:
                        count += 1
        
        self.stdout.write(f"    {count} lecons creees")
