def analyser_question(question):
    question = question.lower()

    if any(mot in question for mot in ["addition", "somme", "+"]):
        return "addition"

    if any(mot in question for mot in ["soustraction", "différence", "-"]):
        return "soustraction"

    if any(mot in question for mot in ["multiplication", "produit", "fois"]):
        return "multiplication"

    if any(mot in question for mot in ["division", "partage", "/"]):
        return "division"

    return "inconnue"
