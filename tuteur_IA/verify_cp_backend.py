
import os
import django
import sys
import json

# Setup Django environment
sys.path.append('c:/Users/INSPIRON/Desktop/Projet Web/tuteur_IA')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'tuteur_IA.settings')
django.setup()

from intelligence.knowledge import cp_content
from intelligence import cp_service

def test_generators():
    print("Testing Content Generators...")
    categories = ['counting', 'addition', 'subtraction', 'letter', 'word', 'story', 'radio']
    
    for cat in categories:
        print(f"\n--- Testing {cat} ---")
        try:
            # Test direct content generation
            if cat == 'radio':
                ex = cp_content.get_radio_exercise()
            elif cat == 'story':
                ex = cp_content.get_story_exercise()
            else:
                # For others, we might need to check how cp_service calls them or specific functions
                # But cp_service.get_exercise_by_category is the main entry point
                ex = cp_service.get_exercise_by_category(cat)
            
            if ex:
                print(f"[OK] Success. Type: {ex.get('type')}")
                # print(json.dumps(ex, indent=2, ensure_ascii=False))
                
                # Check for critical fields
                if 'question_visual' not in ex:
                    print("[FAIL] Missing 'question_visual'")
                if 'options' not in ex:
                    print("[FAIL] Missing 'options'")
                    
                if cat == 'radio':
                    if 'host_data' not in ex:
                         print("[FAIL] Radio missing 'host_data'")
                    else:
                        print(f"   Host: {ex['host_data']['name']}")
            else:
                print("[FAIL] Returned None")
                
        except Exception as e:
            print(f"[FAIL] Error: {e}")

if __name__ == "__main__":
    test_generators()
