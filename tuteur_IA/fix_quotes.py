# Fix script for single-quoted strings containing apostrophes
import re

filepath = r'c:\Users\INSPIRON\Desktop\Projet Web\tuteur_IA\intelligence\management\commands\populate_curriculum.py'

with open(filepath, 'r', encoding='utf-8') as f:
    lines = f.readlines()

fixed_lines = []
for line in lines:
    # Check if line has a pattern like ('X', 'Y'Z') where Y'Z would be a broken string
    # Fix: replace single quotes in tuple definitions with double quotes
    
    # Pattern: ('Chapter', 'Title with apostrophe
    # Fix tuples where second element has apostrophe
    if "', '" in line and line.strip().startswith("("):
        # Replace single quotes around strings with double quotes  
        line = re.sub(r"\('([^']+)', '([^']*'[^']+)'", r'("\1", "\2"', line)
    
    fixed_lines.append(line)

with open(filepath, 'w', encoding='utf-8') as f:
    f.writelines(fixed_lines)

print('Fixed quote patterns')
