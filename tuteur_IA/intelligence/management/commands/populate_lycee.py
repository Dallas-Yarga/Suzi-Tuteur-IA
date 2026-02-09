# intelligence/management/commands/populate_lycee.py
"""
Commande Django pour peupler la base de données avec le programme scolaire
du lycée au Burkina Faso (Seconde à Terminale)
"""
from django.core.management.base import BaseCommand
from intelligence.models import Subject, SchoolLevel, Lesson


class Command(BaseCommand):
    help = "Peuple le curriculum du lycée Burkina Faso (2nde-Tle)"

    def handle(self, *args, **options):
        self.stdout.write("Création du programme scolaire du lycée...\n")
        
        levels = self.create_levels()
        subjects = self.create_subjects()
        
        self.create_francais_lessons(subjects["Francais"], levels)
        self.create_philosophie_lessons(subjects["Philosophie"], levels)
        self.create_maths_lessons(subjects["Mathematiques"], levels)
        self.create_physique_lessons(subjects["Physique-Chimie"], levels)
        self.create_svt_lessons(subjects["SVT"], levels)
        self.create_histoire_geo_lessons(subjects["Histoire-Geographie"], levels)
        self.create_anglais_lessons(subjects["Anglais"], levels)
        self.create_economie_lessons(subjects["Economie"], levels)
        
        self.stdout.write(self.style.SUCCESS("\nProgramme du lycée créé avec succès !"))
        self.stdout.write(f"   - {SchoolLevel.objects.count()} niveaux")
        self.stdout.write(f"   - {Subject.objects.count()} matières")
        self.stdout.write(f"   - {Lesson.objects.count()} leçons")

    def create_levels(self):
        self.stdout.write("  Création des niveaux...")
        levels_data = [
            ("Seconde", "lycee", 11),
            ("Première", "lycee", 12),
            ("Terminale", "lycee", 13),
        ]
        
        levels = {}
        for name, cycle, order in levels_data:
            level, created = SchoolLevel.objects.get_or_create(
                name=name, defaults={"cycle": cycle, "order": order}
            )
            levels[name] = level
            self.stdout.write(f"    {name} {'créé' if created else 'existant'}")
        return levels

    def create_subjects(self):
        self.stdout.write("  Création des matières...")
        subjects_data = [
            ("Francais", "📝", "#EC4899", 1),
            ("Philosophie", "🤔", "#8B5CF6", 2),
            ("Mathematiques", "🔢", "#3B82F6", 3),
            ("Physique-Chimie", "⚗️", "#6366F1", 4),
            ("SVT", "🌱", "#10B981", 5),
            ("Histoire-Geographie", "🌍", "#F59E0B", 6),
            ("Anglais", "🇬🇧", "#EF4444", 7),
            ("Economie", "📊", "#14B8A6", 8),
        ]
        
        subjects = {}
        for name, icon, color, order in subjects_data:
            subject, created = Subject.objects.get_or_create(
                name=name, defaults={"icon": icon, "color": color, "order": order}
            )
            subjects[name] = subject
        return subjects

    def create_lesson(self, subject, level, chapter, title, explanation, order=0):
        lesson, created = Lesson.objects.get_or_create(
            subject=subject, level=level, title=title,
            defaults={"chapter": chapter, "explanation": explanation, "order": order}
        )
        return lesson, created

    # ==================== FRANÇAIS ====================
    def create_francais_lessons(self, subject, levels):
        self.stdout.write("  📝 Création des leçons de Français...")
        
        lessons_seconde = [
            ("Genres", "Le roman", "Le roman est un récit en prose qui développe des personnages et une intrigue. Types : réaliste, psychologique, historique."),
            ("Genres", "La poésie", "La poésie utilise le rythme, les sonorités et les images. Vers, strophes, rimes. Poésie classique et moderne."),
            ("Genres", "Le théâtre", "Art de la représentation. Comédie, tragédie, drame. Règles classiques : unités de temps, lieu, action."),
            ("Genres", "L'essai", "Texte argumentatif où l'auteur expose ses idées. Réflexion personnelle sur un sujet."),
            ("Stylistique", "Les figures de style", "Métaphore, comparaison, personnification, hyperbole, antithèse, oxymore, anaphore."),
            ("Expression", "La dissertation littéraire", "Introduction (amorce, problématique, plan), développement (thèse, antithèse, synthèse), conclusion."),
            ("Expression", "Le commentaire composé", "Analyser un texte selon des axes de lecture. Relever procédés et effets produits."),
            ("Expression", "Le résumé-discussion", "Résumer un texte en un quart puis discuter la thèse de l'auteur."),
        ]
        
        lessons_premiere = [
            ("Littérature", "Le Moyen-Âge et la Renaissance", "Chanson de Roland, poésie courtoise. Rabelais, Montaigne, Ronsard, Du Bellay."),
            ("Littérature", "Le classicisme (XVIIe)", "Règles classiques. Molière, Corneille, Racine, La Fontaine, La Bruyère."),
            ("Littérature", "Les Lumières (XVIIIe)", "Mouvement philosophique. Voltaire, Montesquieu, Rousseau, Diderot."),
            ("Littérature", "Le romantisme (XIXe)", "Exaltation des sentiments. Victor Hugo, Lamartine, Musset, Chateaubriand."),
            ("Littérature africaine", "Introduction à la littérature africaine", "Naissance de la littérature africaine écrite. Contexte colonial et post-colonial."),
            ("Littérature africaine", "Sembène Ousmane", "Les Bouts de bois de Dieu. Engagement social et politique."),
            ("Littérature africaine", "Mariama Bâ", "Une si longue lettre. Condition féminine en Afrique."),
            ("Argumentation", "Les techniques argumentatives", "Thèse, arguments, exemples. Concession, réfutation. Connecteurs logiques."),
        ]
        
        lessons_terminale = [
            ("Littérature", "Le réalisme et le naturalisme", "Balzac, Flaubert, Zola. Description objective de la société."),
            ("Littérature", "Le symbolisme et le surréalisme", "Baudelaire, Verlaine, Rimbaud. Breton, Éluard. L'inconscient et le rêve."),
            ("Littérature africaine", "La Négritude", "Mouvement littéraire et politique. Césaire, Senghor, Damas. Revalorisation de la culture noire."),
            ("Littérature africaine", "Ahmadou Kourouma", "Les Soleils des indépendances, Allah n'est pas obligé. Critique sociale."),
            ("Littérature africaine", "Amadou Hampâté Bâ", "L'Étrange destin de Wangrin. Tradition orale et sagesse africaine."),
            ("Expression", "L'essai littéraire", "Développer une réflexion personnelle et argumentée sur une question littéraire."),
            ("Préparation BAC", "Méthodologie de l'épreuve", "Gestion du temps, choix du sujet, structuration du devoir, relecture."),
        ]
        
        for o, (c, t, e) in enumerate(lessons_seconde, 1):
            self.create_lesson(subject, levels["Seconde"], c, t, e, o)
        for o, (c, t, e) in enumerate(lessons_premiere, 1):
            self.create_lesson(subject, levels["Première"], c, t, e, o)
        for o, (c, t, e) in enumerate(lessons_terminale, 1):
            self.create_lesson(subject, levels["Terminale"], c, t, e, o)

    # ==================== PHILOSOPHIE ====================
    def create_philosophie_lessons(self, subject, levels):
        self.stdout.write("  🤔 Création des leçons de Philosophie...")
        
        lessons_premiere = [
            ("Le sujet", "La conscience", "La conscience est la connaissance immédiate que l'esprit a de lui-même et du monde."),
            ("Le sujet", "L'inconscient", "Freud : l'inconscient contient pulsions, désirs refoulés. Ça, Moi, Surmoi."),
            ("Le sujet", "Le désir", "Le désir est manque et élan vers ce qui nous fait défaut. Désir vs besoin."),
            ("La culture", "Le langage", "Le langage est-il un simple outil ou structure-t-il notre pensée ?"),
            ("La culture", "L'art", "L'art imite-t-il la nature ou crée-t-il une réalité nouvelle ? Le beau."),
            ("La culture", "Le travail", "Le travail est-il libérateur ou aliénant ? Transformation de la nature."),
        ]
        
        lessons_terminale = [
            ("La raison", "Théorie et expérience", "La connaissance vient-elle de l'expérience (empirisme) ou de la raison (rationalisme) ?"),
            ("La raison", "La vérité", "Qu'est-ce que la vérité ? Critères de vérité. Vérité et opinion."),
            ("La raison", "La démonstration", "La démonstration part de prémisses pour arriver à une conclusion nécessaire."),
            ("La politique", "L'État", "L'État est-il un mal nécessaire ? Contrat social. Hobbes, Locke, Rousseau."),
            ("La politique", "La justice", "Justice distributive et commutative. Égalité et équité. Rawls."),
            ("La politique", "La liberté politique", "Liberté négative (absence de contrainte) et positive (capacité d'agir)."),
            ("La morale", "Le devoir", "Kant : agir par devoir vs conformément au devoir. L'impératif catégorique."),
            ("La morale", "Le bonheur", "Le bonheur est-il le souverain bien ? Épicure, stoïciens, eudémonisme."),
            ("Auteurs", "Platon et Aristote", "Platon : monde des Idées, allégorie de la caverne. Aristote : logique, éthique."),
            ("Auteurs", "Descartes", "Le cogito, le doute méthodique. 'Je pense donc je suis.'"),
            ("Auteurs", "Kant", "Critique de la raison pure. Distinction phénomène/noumène. Morale du devoir."),
            ("Méthodologie", "La dissertation philosophique", "Analyser le sujet, problématiser, construire un plan dialectique."),
            ("Méthodologie", "L'explication de texte", "Dégager la thèse, la structure, les concepts clés. Discuter."),
        ]
        
        for o, (c, t, e) in enumerate(lessons_premiere, 1):
            self.create_lesson(subject, levels["Première"], c, t, e, o)
        for o, (c, t, e) in enumerate(lessons_terminale, 1):
            self.create_lesson(subject, levels["Terminale"], c, t, e, o)

    # ==================== MATHÉMATIQUES ====================
    def create_maths_lessons(self, subject, levels):
        self.stdout.write("  🔢 Création des leçons de Mathématiques...")
        
        lessons_seconde = [
            ("Nombres", "Ensembles de nombres", "ℕ (naturels), ℤ (relatifs), ℚ (rationnels), ℝ (réels). Propriétés et opérations."),
            ("Nombres", "Calcul numérique et littéral", "Développer, factoriser, simplifier des expressions. Puissances et racines."),
            ("Nombres", "Valeur absolue et ordre", "Valeur absolue : distance à zéro. Ordre dans ℝ, intervalles."),
            ("Équations", "Équations du premier degré", "Résoudre ax + b = 0. Équations produit, quotient."),
            ("Équations", "Inéquations", "Résoudre ax + b < 0. Tableaux de signes."),
            ("Équations", "Systèmes d'équations", "Résoudre un système de 2 équations à 2 inconnues. Substitution, combinaison."),
            ("Fonctions", "Généralités sur les fonctions", "Définition, ensemble de définition, image, antécédent. Courbe représentative."),
            ("Fonctions", "Fonctions affines", "f(x) = ax + b. Coefficient directeur, ordonnée à l'origine."),
            ("Fonctions", "Fonction carrée et inverse", "f(x) = x² (parabole), f(x) = 1/x (hyperbole). Variations."),
            ("Géométrie", "Vecteurs du plan", "Définition, coordonnées, opérations. Vecteurs colinéaires."),
            ("Géométrie", "Trigonométrie", "Cercle trigonométrique. cos, sin, tan. Angles orientés."),
            ("Statistiques", "Statistiques descriptives", "Moyenne, médiane, quartiles, écart-type, variance."),
        ]
        
        lessons_premiere = [
            ("Analyse", "Dérivation", "Nombre dérivé, fonction dérivée. Formules de dérivation. Tangente."),
            ("Analyse", "Applications de la dérivation", "Sens de variation, extrema. Études de fonctions."),
            ("Analyse", "Suites numériques", "Suites arithmétiques : Un = U0 + n×r. Suites géométriques : Un = U0 × q^n."),
            ("Algèbre", "Second degré", "ax² + bx + c = 0. Discriminant Δ = b² - 4ac. Factorisation."),
            ("Algèbre", "Polynômes", "Degré, racines, factorisation. Division euclidienne."),
            ("Géométrie", "Produit scalaire", "u⃗·v⃗ = ||u⃗|| × ||v⃗|| × cos(θ). Applications : orthogonalité, distances."),
            ("Probabilités", "Dénombrement", "Arrangements A(n,p), combinaisons C(n,p), permutations n!"),
            ("Probabilités", "Probabilités conditionnelles", "P(A|B) = P(A∩B)/P(B). Indépendance. Formule de Bayes."),
        ]
        
        lessons_terminale = [
            ("Analyse", "Limites", "Limite en un point, à l'infini. Formes indéterminées. Asymptotes."),
            ("Analyse", "Continuité", "Fonction continue sur un intervalle. Théorème des valeurs intermédiaires."),
            ("Analyse", "Fonction exponentielle", "exp(x) = e^x. Propriétés : exp(a+b) = exp(a)×exp(b). Dérivée."),
            ("Analyse", "Fonction logarithme", "ln(x) = log naturel. ln(ab) = ln(a) + ln(b). Dérivée."),
            ("Analyse", "Intégration", "Primitive, intégrale définie. Calcul d'aires. Intégration par parties."),
            ("Analyse", "Équations différentielles", "y' = ay : solution y = Ce^(ax). Applications."),
            ("Algèbre", "Nombres complexes", "z = a + bi. Module, argument. Forme exponentielle. Racines."),
            ("Géométrie", "Géométrie dans l'espace", "Droites et plans. Vecteurs de l'espace. Équations."),
            ("Probabilités", "Variables aléatoires", "Espérance, variance. Loi binomiale. Loi normale."),
            ("Préparation BAC", "Problèmes de synthèse", "Combiner analyse, algèbre, géométrie. Raisonnement rigoureux."),
        ]
        
        for o, (c, t, e) in enumerate(lessons_seconde, 1):
            self.create_lesson(subject, levels["Seconde"], c, t, e, o)
        for o, (c, t, e) in enumerate(lessons_premiere, 1):
            self.create_lesson(subject, levels["Première"], c, t, e, o)
        for o, (c, t, e) in enumerate(lessons_terminale, 1):
            self.create_lesson(subject, levels["Terminale"], c, t, e, o)

    # ==================== PHYSIQUE-CHIMIE ====================
    def create_physique_lessons(self, subject, levels):
        self.stdout.write("  ⚗️ Création des leçons de Physique-Chimie...")
        
        lessons_seconde = [
            ("Optique", "Lois de la réflexion et réfraction", "Miroirs : angle d'incidence = angle de réflexion. Réfraction : loi de Snell-Descartes."),
            ("Optique", "Les lentilles", "Lentilles convergentes et divergentes. Formation des images. L'œil humain."),
            ("Mécanique", "Mouvement et vitesse", "Référentiel, trajectoire. Vitesse moyenne v = d/t. Accélération."),
            ("Mécanique", "Les forces", "Force : grandeur vectorielle. Poids P = mg. Équilibre des forces."),
            ("Électricité", "Circuit électrique", "Générateur, récepteurs, fils. Tension U, intensité I. Loi d'Ohm U = RI."),
            ("Chimie", "Structure de l'atome", "Protons, neutrons, électrons. Numéro atomique Z, nombre de masse A."),
            ("Chimie", "Classification périodique", "Organisation des éléments. Familles chimiques. Configuration électronique."),
            ("Chimie", "Liaisons chimiques", "Liaison ionique, covalente. Molécules, ions."),
            ("Chimie", "Réactions chimiques", "Équation-bilan. Conservation de la masse. Stœchiométrie."),
            ("Chimie", "Solutions aqueuses", "Concentration molaire C = n/V. Dilution C1V1 = C2V2. pH."),
        ]
        
        lessons_premiere = [
            ("Mécanique", "Cinématique", "Mouvement rectiligne uniforme et uniformément varié. Équations horaires."),
            ("Mécanique", "Lois de Newton", "1ère loi : inertie. 2ème loi : F = ma. 3ème loi : action-réaction."),
            ("Mécanique", "Travail et énergie", "W = F×d×cos(θ). Énergie cinétique Ec = ½mv². Énergie potentielle."),
            ("Électricité", "Lois de Kirchhoff", "Loi des nœuds (courants). Loi des mailles (tensions)."),
            ("Électricité", "Puissance électrique", "P = UI. Énergie E = Pt. Effet Joule."),
            ("Chimie", "Cinétique chimique", "Vitesse de réaction. Facteurs : température, concentration, catalyseur."),
            ("Chimie", "Oxydoréduction", "Oxydation : perte d'électrons. Réduction : gain d'électrons. Couples ox/red."),
            ("Chimie", "Piles électrochimiques", "Anode, cathode. Réaction spontanée. f.é.m."),
        ]
        
        lessons_terminale = [
            ("Ondes", "Ondes mécaniques", "Propagation, période, fréquence, longueur d'onde. λ = v/f."),
            ("Ondes", "Ondes électromagnétiques", "Spectre électromagnétique. Lumière : double nature."),
            ("Ondes", "Interférences et diffraction", "Interférences constructives et destructives. Diffraction."),
            ("Électricité", "Circuit RLC", "Oscillations. Résonance. Impédance."),
            ("Nucléaire", "Radioactivité", "Désintégration α, β, γ. Demi-vie. Décroissance exponentielle."),
            ("Nucléaire", "Réactions nucléaires", "Fission, fusion. Défaut de masse. E = mc²."),
            ("Chimie organique", "Les alcanes", "Formule CnH2n+2. Nomenclature. Combustion."),
            ("Chimie organique", "Alcools et acides", "Groupes fonctionnels -OH, -COOH. Estérification."),
            ("Chimie organique", "Réactions organiques", "Substitution, addition, élimination. Polymérisation."),
        ]
        
        for o, (c, t, e) in enumerate(lessons_seconde, 1):
            self.create_lesson(subject, levels["Seconde"], c, t, e, o)
        for o, (c, t, e) in enumerate(lessons_premiere, 1):
            self.create_lesson(subject, levels["Première"], c, t, e, o)
        for o, (c, t, e) in enumerate(lessons_terminale, 1):
            self.create_lesson(subject, levels["Terminale"], c, t, e, o)

    # ==================== SVT ====================
    def create_svt_lessons(self, subject, levels):
        self.stdout.write("  🌱 Création des leçons de SVT...")
        
        lessons_seconde = [
            ("Cellule", "Structure de la cellule", "Membrane plasmique, cytoplasme, noyau. Organites : mitochondries, réticulum, ribosomes."),
            ("Cellule", "Cellule animale vs végétale", "Cellule végétale : paroi, vacuole, chloroplastes. Cellule animale : centrioles."),
            ("Métabolisme", "La photosynthèse", "6CO₂ + 6H₂O + lumière → C₆H₁₂O₆ + 6O₂. Chloroplastes, chlorophylle."),
            ("Métabolisme", "La respiration cellulaire", "C₆H₁₂O₆ + 6O₂ → 6CO₂ + 6H₂O + ATP. Mitochondries."),
            ("Géologie", "Structure de la Terre", "Croûte, manteau, noyau. Lithosphère, asthénosphère."),
            ("Géologie", "Les roches", "Roches magmatiques, sédimentaires, métamorphiques. Cycle des roches."),
        ]
        
        lessons_premiere = [
            ("Génétique", "La mitose", "Division cellulaire équationnelle. Phases : prophase, métaphase, anaphase, télophase."),
            ("Génétique", "La méiose", "Division réductionnelle puis équationnelle. Formation des gamètes."),
            ("Génétique", "ADN et information génétique", "Structure en double hélice. Nucléotides A, T, G, C. Réplication."),
            ("Génétique", "Synthèse des protéines", "Transcription (ADN → ARNm), traduction (ARNm → protéine). Code génétique."),
            ("Génétique", "Lois de Mendel", "Dominance, ségrégation, assortiment indépendant. Croisements."),
            ("Géologie", "Tectonique des plaques", "Plaques lithosphériques. Dorsales, subduction, collision."),
            ("Immunologie", "Le système immunitaire", "Immunité innée : barrières, phagocytes. Immunité adaptative : lymphocytes."),
            ("Immunologie", "Vaccins et sérothérapie", "Vaccination : mémoire immunitaire. Sérum : anticorps passifs."),
        ]
        
        lessons_terminale = [
            ("Évolution", "Génétique des populations", "Fréquences alléliques. Dérive génétique. Sélection naturelle."),
            ("Évolution", "L'évolution des espèces", "Darwin. Mécanismes évolutifs. Spéciation."),
            ("Évolution", "Les preuves de l'évolution", "Fossiles, anatomie comparée, biologie moléculaire."),
            ("Neurophysiologie", "Le neurone", "Structure : corps cellulaire, axone, dendrites. Potentiel d'action."),
            ("Neurophysiologie", "La synapse", "Transmission synaptique. Neurotransmetteurs. Intégration."),
            ("Physiologie", "Régulation de la glycémie", "Insuline (hypoglycémiante), glucagon (hyperglycémiant). Diabètes."),
            ("Physiologie", "Reproduction humaine", "Cycles ovarien et utérin. Fécondation. Contraception."),
            ("Géologie", "Histoire de la Terre", "Ères géologiques. Grandes extinctions. Paléontologie."),
        ]
        
        for o, (c, t, e) in enumerate(lessons_seconde, 1):
            self.create_lesson(subject, levels["Seconde"], c, t, e, o)
        for o, (c, t, e) in enumerate(lessons_premiere, 1):
            self.create_lesson(subject, levels["Première"], c, t, e, o)
        for o, (c, t, e) in enumerate(lessons_terminale, 1):
            self.create_lesson(subject, levels["Terminale"], c, t, e, o)

    # ==================== HISTOIRE-GÉOGRAPHIE ====================
    def create_histoire_geo_lessons(self, subject, levels):
        self.stdout.write("  🌍 Création des leçons d'Histoire-Géographie...")
        
        lessons_seconde = [
            ("Histoire", "Les grandes civilisations antiques", "Mésopotamie, Égypte, Grèce, Rome. Apports à l'humanité."),
            ("Histoire", "Le Moyen-Âge", "Féodalité en Europe. Empires africains : Ghana, Mali, Songhaï."),
            ("Histoire", "L'Afrique précoloniale", "Royaumes et empires. Organisation sociale et politique."),
            ("Géographie", "La Terre : repères", "Continents, océans. Relief mondial. Grandes zones climatiques."),
            ("Géographie", "Population mondiale", "Répartition, densité. Croissance démographique. Migrations."),
            ("Géographie", "L'urbanisation", "Villes et mégapoles. Problèmes urbains. Exode rural."),
        ]
        
        lessons_premiere = [
            ("Histoire", "Les grandes découvertes", "Motivations, routes, conséquences. Premiers contacts Europe-Afrique-Amérique."),
            ("Histoire", "La traite négrière", "Commerce triangulaire. Conditions des esclaves. Abolition."),
            ("Histoire", "Les révolutions", "Révolution américaine (1776), française (1789), industrielle."),
            ("Histoire", "Les résistances africaines", "Opposition à la pénétration coloniale. Figures de la résistance."),
            ("Géographie", "L'Afrique physique et humaine", "Relief, climat, végétation. Peuples, langues, religions."),
            ("Géographie", "L'économie africaine", "Agriculture, ressources minières. Industrialisation. Défis."),
        ]
        
        lessons_terminale = [
            ("Histoire", "La colonisation de l'Afrique", "Conférence de Berlin (1885). Partage de l'Afrique. Administration coloniale."),
            ("Histoire", "Les deux guerres mondiales", "Causes, déroulement, conséquences. Participation africaine."),
            ("Histoire", "Décolonisation et indépendances", "Mouvements de libération. Indépendances africaines. Néocolonialisme."),
            ("Histoire", "Le Burkina Faso", "Haute-Volta → Burkina. Thomas Sankara. Défis contemporains."),
            ("Géographie", "La mondialisation", "Flux économiques, culturels. Inégalités Nord-Sud. Multinationales."),
            ("Géographie", "Les grandes puissances", "USA, Chine, UE. Émergents : Brésil, Inde. Géopolitique."),
            ("Géographie", "Le Burkina Faso", "Régions, économie. Agriculture, mines. Population. Défis."),
        ]
        
        for o, (c, t, e) in enumerate(lessons_seconde, 1):
            self.create_lesson(subject, levels["Seconde"], c, t, e, o)
        for o, (c, t, e) in enumerate(lessons_premiere, 1):
            self.create_lesson(subject, levels["Première"], c, t, e, o)
        for o, (c, t, e) in enumerate(lessons_terminale, 1):
            self.create_lesson(subject, levels["Terminale"], c, t, e, o)

    # ==================== ANGLAIS ====================
    def create_anglais_lessons(self, subject, levels):
        self.stdout.write("  🇬🇧 Création des leçons d'Anglais...")
        
        lessons_seconde = [
            ("Grammar", "Tenses review", "Present simple/continuous, past simple/continuous, present perfect, future."),
            ("Grammar", "Modal verbs", "Can, could, may, might, must, should, would. Meanings and uses."),
            ("Grammar", "Passive voice", "Subject receives action. Be + past participle. By + agent."),
            ("Vocabulary", "Education and career", "School system, subjects, exams. Jobs, professions, skills."),
            ("Vocabulary", "Health and environment", "Body, illnesses, healthy lifestyle. Climate, pollution, sustainability."),
            ("Skills", "Letter writing", "Formal and informal letters. Structure, formulas, register."),
        ]
        
        lessons_premiere = [
            ("Grammar", "Reported speech", "Say/tell + object + that. Tense and pronoun changes."),
            ("Grammar", "Conditionals", "Zero, first, second, third conditionals. Mixed conditionals."),
            ("Grammar", "Relative clauses", "Defining and non-defining. Who, which, that, whose, where."),
            ("Literature", "Introduction to English literature", "Major periods and authors. Poetry, drama, fiction."),
            ("Civilization", "The UK and the USA", "History, government, culture. Anglophone world."),
            ("Skills", "Essay writing", "Introduction, body, conclusion. Argumentative essays."),
        ]
        
        lessons_terminale = [
            ("Grammar", "Advanced grammar", "Inversion, cleft sentences, emphasis. Complex sentences."),
            ("Literature", "Literary analysis", "Themes, characters, style. Commenting on extracts."),
            ("Topics", "Globalization", "World trade, cultural exchange, technology. Pros and cons."),
            ("Topics", "Social issues", "Inequality, discrimination, human rights. Debate skills."),
            ("Skills", "Translation", "English to French, French to English. False friends, idioms."),
            ("BAC Prep", "Exam techniques", "Comprehension, expression, methodology. Time management."),
        ]
        
        for o, (c, t, e) in enumerate(lessons_seconde, 1):
            self.create_lesson(subject, levels["Seconde"], c, t, e, o)
        for o, (c, t, e) in enumerate(lessons_premiere, 1):
            self.create_lesson(subject, levels["Première"], c, t, e, o)
        for o, (c, t, e) in enumerate(lessons_terminale, 1):
            self.create_lesson(subject, levels["Terminale"], c, t, e, o)

    # ==================== ÉCONOMIE ====================
    def create_economie_lessons(self, subject, levels):
        self.stdout.write("  📊 Création des leçons d'Économie...")
        
        lessons_seconde = [
            ("Bases", "Besoins, biens et services", "Besoins primaires et secondaires. Biens de consommation et de production."),
            ("Bases", "Les agents économiques", "Ménages, entreprises, État, banques, reste du monde. Fonctions."),
            ("Bases", "Le marché", "Offre et demande. Formation des prix. Équilibre du marché."),
            ("Bases", "La monnaie", "Fonctions : unité de compte, moyen de paiement, réserve de valeur."),
        ]
        
        lessons_premiere = [
            ("Économie", "La production", "Facteurs de production : travail, capital. Productivité."),
            ("Économie", "La consommation", "Revenu, épargne, consommation. Coefficient budgétaire."),
            ("Économie", "Le circuit économique", "Flux réels et monétaires. Équilibre emplois-ressources."),
            ("Sociologie", "La socialisation", "Primaire (famille) et secondaire (école, travail). Normes et valeurs."),
            ("Sociologie", "Famille et société", "Évolution de la famille. Rôles sociaux. Inégalités."),
        ]
        
        lessons_terminale = [
            ("Économie", "La croissance économique", "PIB, taux de croissance. Facteurs de croissance. Développement."),
            ("Économie", "Le commerce international", "Avantages comparatifs. Libre-échange vs protectionnisme. OMC."),
            ("Économie", "Inflation et chômage", "Causes et conséquences. Politiques économiques."),
            ("Économie", "L'économie africaine", "Ressources, défis. UEMOA, CEDEAO. Intégration régionale."),
            ("Sociologie", "Stratification sociale", "Classes sociales. Mobilité sociale. Inégalités."),
            ("Méthodologie", "L'épreuve du BAC", "Dissertation économique. Étude de documents."),
        ]
        
        for o, (c, t, e) in enumerate(lessons_seconde, 1):
            self.create_lesson(subject, levels["Seconde"], c, t, e, o)
        for o, (c, t, e) in enumerate(lessons_premiere, 1):
            self.create_lesson(subject, levels["Première"], c, t, e, o)
        for o, (c, t, e) in enumerate(lessons_terminale, 1):
            self.create_lesson(subject, levels["Terminale"], c, t, e, o)
