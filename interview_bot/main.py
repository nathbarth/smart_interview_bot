from utils import read_cv, parse_cv_flexible
import json
from questions import generate_questions

cv_text = read_cv('data/cv_samples/mon_cv.pdf')  # mets le chemin de ton CV ici
print(cv_text)

cv_data = parse_cv_flexible(cv_text)
print(json.dumps(cv_data, ensure_ascii=False, indent=2))

offer_text = read_cv("data/offers/offers.txt") # adapter le nom
offer_data = {
  "competences": ["SEO", "Google Analytics", "Python"],
  # tu peux ajouter d'autres clés : titre, entreprise, etc.
}


qs = generate_questions(cv_data, offer_data)
results = {}   # <- Initialise le dictionnaire !

for q in qs:
    print(q)
    response = input("Votre réponse : ")
    results[q] = response