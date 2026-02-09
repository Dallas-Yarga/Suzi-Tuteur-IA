# 🚀 Guide de Configuration - Suzi Intelligence

## ✅ Ce qui a été fait

Suzi a été amélioré avec :
- **Intelligence IA** : Intégration de Groq pour des réponses adaptatives
- **Support LaTeX** : Rendu professionnel des formules mathématiques
- **Markdown** : Réponses formatées et structurées

## 🔧 Configuration Requise

### 1. Obtenir une clé API Groq (GRATUIT)

1. Va sur **https://console.groq.com**
2. Crée un compte (gratuit)
3. Génère une clé API
4. Copie la clé API

### 2. Configurer Suzi

Ouvre le fichier `.env` dans le dossier `tuteur_IA` et remplace la ligne :

```env
GROQ_API_KEY=
```

Par :

```env
GROQ_API_KEY=ta_cle_api_ici
```

### 3. Redémarrer le serveur

Arrête le serveur actuel (Ctrl+C dans le terminal) et relance-le :

```bash
python manage.py runserver 8000
```

## 🎯 Comment ça marche

### Mode Hybride Intelligent

Suzi fonctionne maintenant en **mode hybride** :

1. **Sans clé API** : Utilise les templates prédéfinis (comme avant)
2. **Avec clé API** : Génère des réponses intelligentes et personnalisées

### Exemples de questions à tester

**Calculs simples :**
- "Combien font 5 + 6 ?"
- "Calcule 57 + 12 - 20 / 2"

**Explications :**
- "C'est quoi l'addition ?"
- "Explique-moi pourquoi (a+b)² = a² + 2ab + b²"
- "Donne-moi un exemple de multiplication"

**Niveaux différents :**
- Sélectionne un niveau (CP, 6e, Terminale) dans la sidebar
- Pose la même question pour voir l'adaptation !

## ✨ Nouveautés

### Formules LaTeX

Les réponses mathématiques utilisent maintenant LaTeX :
- **Inline** : $x + 5 = 12$
- **Block** : $$\\frac{a}{b} + \\frac{c}{d}$$

### Markdown

Les réponses sont formatées avec :
- **Gras**, *italique*
- Listes à puces
- Titres structurés
- Code blocks

### Réponses IA

Avec la clé API configurée, Suzi :
- Adapte son langage au niveau scolaire
- Génère des exemples variés
- Explique de manière pédagogique
- Reste bienveillant et encourageant

## 🐛 Résolution de problèmes

**"Suzi ne répond pas intelligemment"**
→ Vérifie que ta clé API est bien configurée dans `.env`

**"Erreur au démarrage"**
→ Assure-toi que `requests` et `python-dotenv` sont installés :
```bash
pip install requests python-dotenv
```

**"Les formulas LaTeX ne s'affichent pas"**
→ Vérifie que ta connexion internet fonctionne (nécessaire pour MathJax CDN)

## 📚 Fichiers modifiés

- `intelligence/ai_service.py` - Service IA Groq
- `intelligence/brain.py` - Cerveau hybride (IA + templates)
- `intelligence/calculator.py` - Calculs avec LaTeX
- `intelligence/latex_formatter.py` - Formatter LaTeX
- `templates/index.html` - Support MathJax et Markdown
- `static/css/style.css` - Styles LaTeX
- `tuteur_IA/settings.py` - Chargement variables d'environnement

## 🎉 C'est prêt !

Suzi est maintenant intelligent comme DeepSeek ! 
Configure ta clé API et teste-le !
