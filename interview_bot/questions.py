def generate_questions(cv_data, offer_data):
    questions = []

    # Question d'ouverture sur le candidat
    if "nom" in cv_data:
        questions.append(f"Bonjour {cv_data['nom']}, pouvez-vous vous présenter en quelques mots ?")

    # Question sur le poste visé ou le titre dans le CV
    if "poste" in cv_data:
        questions.append(f"Qu'est-ce qui vous motive à exercer le poste de {cv_data['poste']} ?")

    # Expérience spécifique
    if "experiences" in cv_data and cv_data["experiences"]:
        questions.append("Pouvez-vous détailler l'une de vos expériences professionnelles marquantes ?")
        # On prend juste les 2-3 premières pour éviter la répétition
        for exp in cv_data["experiences"][:3]:
            questions.append(f"Qu'avez-vous appris durant votre expérience : {exp} ?")

    # Question générale sur les compétences
    if "competences" in cv_data and cv_data["competences"]:
        questions.append(f"Quelles sont selon vous vos 2 compétences principales et leur importance pour ce poste ?")
        for comp in cv_data["competences"][:2]:
            questions.append(f"Dans quel contexte avez-vous utilisé la compétence {comp} ?")

    # Compétence demandée dans l’offre non présente dans le CV
    for skill in offer_data.get('competences', []):
        if skill not in cv_data.get('competences', []):
            questions.append(f"L’offre mentionne la compétence {skill}. Comment pourriez-vous acquérir ou renforcer cette compétence ?")

    # Question sur la motivation pour le poste/offre
    if "titre" in offer_data:
        questions.append(f"Pourquoi souhaitez-vous rejoindre ce poste de {offer_data['titre']} ?")
    return questions

