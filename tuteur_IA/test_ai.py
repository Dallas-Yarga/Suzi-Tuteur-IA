# Test rapide de l'intégration IA
# python test_ai.py

from intelligence.ai_service import is_ai_available, test_connection
from intelligence.latex_formatter import format_simple_operation, auto_format_math_expressions

print("=" * 60)
print("🧪 TEST DE L'INTÉGRATION SUZI INTELLIGENCE")
print("=" * 60)

# Test 1: Disponibilité IA
print("\n1. Test de disponibilité de l'IA:")
print(f"   IA disponible: {is_ai_available()}")

# Test 2: Connexion
print("\n2. Test de connexion Groq:")
result = test_connection()
print(f"   Status: {'✅ OK' if result['success'] else '❌ Échec'}")
print(f"   Message: {result['message']}")

# Test 3: Formatting LaTeX
print("\n3. Test du formatting LaTeX:")
expr = "5 + 6"
result_str = "11"
latex = format_simple_operation(expr, result_str)
print(f"   Expression: {expr} = {result_str}")
print(f"   LaTeX: {latex}")

# Test 4: Auto-formatting
print("\n4. Test auto-formatting:")
text = "Donc 2 + 3 = 5 et la fraction 1/2 est égale à 0.5"
formatted = auto_format_math_expressions(text)
print(f"   Original: {text}")
print(f"   Formaté: {formatted}")

print("\n" + "=" * 60)
print("✅ TESTS TERMINÉS")
print("=" * 60)

# Instructions
print("\n📝 PROCHAINES ÉTAPES:")
print("1. Configure ta clé Groq dans le fichier .env")
print("2. Redémarre le serveur: python manage.py runserver 8000")
print("3. Teste Suzi avec des questions mathématiques !")
print("\n📖 Consulte README_SUZI.md pour plus d'infos")
