# -*- coding: utf-8 -*-
"""Génère le PDF guide Open Data."""
from pathlib import Path
from fpdf import FPDF

OUT = Path(__file__).parent / "Open_Data_Guide_Complet.pdf"
FONTS = Path(r"C:\Windows\Fonts")


class GuidePDF(FPDF):
    def __init__(self):
        super().__init__()
        self.add_font("Arial", "", str(FONTS / "arial.ttf"))
        self.add_font("Arial", "B", str(FONTS / "arialbd.ttf"))
        self.add_font("Arial", "I", str(FONTS / "ariali.ttf"))
        self.set_auto_page_break(auto=True, margin=20)

    def footer(self):
        self.set_y(-15)
        self.set_font("Arial", "I", 8)
        self.set_text_color(120, 120, 120)
        self.cell(0, 10, f"Page {self.page_no()}/{{nb}}", align="C")

    @property
    def w_content(self):
        return self.epw

    def titre_section(self, texte):
        self.ln(4)
        self.set_x(self.l_margin)
        self.set_font("Arial", "B", 13)
        self.set_text_color(0, 0, 145)
        self.multi_cell(self.w_content, 8, texte)
        self.set_text_color(0, 0, 0)
        self.ln(2)

    def paragraphe(self, texte):
        self.set_x(self.l_margin)
        self.set_font("Arial", "", 10)
        self.multi_cell(self.w_content, 6, texte)
        self.ln(2)

    def puce(self, texte):
        self.set_x(self.l_margin)
        self.set_font("Arial", "", 10)
        self.multi_cell(self.w_content, 6, "  -  " + texte)


def main():
    pdf = GuidePDF()
    pdf.alias_nb_pages()
    pdf.add_page()

    w = pdf.w_content
    pdf.set_font("Arial", "B", 22)
    pdf.set_text_color(0, 0, 145)
    pdf.set_x(pdf.l_margin)
    pdf.multi_cell(w, 12, "OPEN DATA", align="C")
    pdf.set_font("Arial", "B", 14)
    pdf.set_x(pdf.l_margin)
    pdf.multi_cell(w, 10, "Guide complet", align="C")
    pdf.ln(6)
    pdf.set_text_color(0, 0, 0)
    pdf.set_font("Arial", "", 11)
    pdf.set_x(pdf.l_margin)
    pdf.multi_cell(
        w,
        7,
        "Comprendre les données ouvertes : définition, objectifs, "
        "utilisation, limites et lien avec le mini-projet communes françaises.",
        align="C",
    )
    pdf.ln(8)
    pdf.set_font("Arial", "I", 10)
    pdf.set_x(pdf.l_margin)
    pdf.multi_cell(w, 6, "Projet : API geo.api.gouv.fr  |  data.gouv.fr", align="C")
    pdf.set_x(pdf.l_margin)
    pdf.multi_cell(w, 6, "Date : mai 2026", align="C")

    pdf.add_page()

    sections = [
        (
            "1. Qu'est-ce que l'open data ?",
            [
                "L'open data (données ouvertes) désigne des informations publiques mises "
                "à disposition gratuitement, dans un format réutilisable (CSV, JSON, API web), "
                "pour que tout le monde puisse les consulter, les analyser ou les intégrer "
                "dans des applications.",
                "Ce ne sont pas des données privées ni des applications payantes. Ce sont "
                "souvent des données produites par l'État, les collectivités ou des organismes "
                "publics, accessibles sur des portails comme data.gouv.fr.",
                "Exemple concret : l'API geo.api.gouv.fr fournit la liste officielle des "
                "communes françaises (nom, code INSEE, population, codes postaux).",
            ],
            False,
        ),
        (
            "2. Open data vs autres termes",
            [
                "Open data = données ouvertes et réutilisables.",
                "Big data = très gros volumes de données (pas forcément ouvertes).",
                "Open source = code logiciel ouvert (ex. Linux).",
                "Open government = transparence de l'action publique.",
            ],
            True,
        ),
        (
            "3. Les principes fondamentaux",
            [
                "Accessibilité : disponibles en ligne, gratuitement.",
                "Réutilisabilité : formats exploitables (CSV, JSON, API).",
                "Non-discrimination : mêmes droits pour tous les utilisateurs.",
                "Licence claire : droits de réutilisation définis.",
                "Qualité : documentation et mise à jour régulières.",
            ],
            True,
        ),
        (
            "4. Objectifs de l'open data",
            [
                "Transparence : comprendre l'action publique et les chiffres officiels.",
                "Confiance : s'appuyer sur des sources vérifiables.",
                "Innovation : permettre la création d'applications et de services.",
                "Efficacité : un référentiel unique pour les administrations.",
                "Démocratie : permettre aux citoyens et journalistes de vérifier les faits.",
            ],
            True,
        ),
        (
            "5. Qui publie des données ouvertes ?",
            [
                "État français (ministères, INSEE).",
                "Régions, départements, communes.",
                "Établissements publics (transports, santé, météo).",
                "Union européenne : data.europa.eu.",
                "Organisations internationales (ONU, Banque mondiale).",
                "Portail national français : www.data.gouv.fr",
            ],
            True,
        ),
        (
            "6. Types de données disponibles",
            [
                "Géographie : communes, codes postaux, cartes.",
                "Population et démographie.",
                "Économie et emploi.",
                "Santé (données agrégées, anonymisées).",
                "Transports, environnement, éducation.",
                "Budgets et marchés publics.",
            ],
            True,
        ),
        (
            "7. Formats courants",
            [
                "CSV : tableaux (Excel).",
                "JSON : web et API.",
                "GeoJSON : cartes et coordonnées GPS.",
                "API REST : données en temps réel sans tout télécharger.",
                "PDF : lecture humaine, moins adapté à la réutilisation automatique.",
            ],
            True,
        ),
        (
            "8. Qu'est-ce qu'une API ?",
            [
                "Une API (Interface de Programmation) permet à un programme — par exemple "
                "un site web — d'interroger un serveur et de recevoir une réponse structurée "
                "(souvent en JSON).",
                "Exemple (projet communes) : requête sur le nom « Lyon » → réponse avec "
                "nom, code INSEE, population, codes postaux.",
                "Technologies du mini-projet : HTML, CSS, JavaScript, fetch(), API REST, JSON.",
            ],
            False,
        ),
        (
            "9. Licences et droits d'usage",
            [
                "Chaque jeu de données possède une licence qui précise si l'on peut "
                "réutiliser, modifier ou commercialiser les données.",
                "En France, la Licence Ouverte autorise en général une large réutilisation "
                "avec mention de la source.",
            ],
            False,
        ),
        (
            "10. Open data et protection des données (RGPD)",
            [
                "L'open data ne signifie pas « tout publier ».",
                "Interdit : données personnelles identifiables (nom + adresse, dossiers médicaux nominatifs).",
                "Autorisé : statistiques agrégées (ex. population totale d'une ville).",
            ],
            True,
        ),
        (
            "11. Limites et défis",
            [
                "Données incomplètes ou obsolètes.",
                "Formats peu exploitables (PDF scannés).",
                "Absence d'API pour certains jeux de données.",
                "Courbe d'apprentissage technique (JSON, programmation).",
                "Qualité variable selon le producteur.",
            ],
            True,
        ),
        (
            "12. Notre mini-projet — ce qu'il fait",
            [
                "Interface : outil de recherche de communes françaises.",
                "Étape 1 : l'utilisateur saisit le nom d'une ville.",
                "Étape 2 : la page interroge l'API geo.api.gouv.fr.",
                "Étape 3 : affichage des résultats (nom, code INSEE, population, codes postaux).",
                "Intérêt pédagogique : démontrer l'usage réel de l'open data avec peu de code, "
                "sans base de données payante.",
            ],
            True,
        ),
        (
            "13. Glossaire",
            [
                "Jeu de données : ensemble cohérent d'informations.",
                "Métadonnées : informations sur les données (date, auteur, description).",
                "Code INSEE : identifiant officiel à 5 chiffres d'une commune.",
                "REST : style standard d'API web.",
                "Réutilisation : exploiter les données dans un autre contexte.",
                "Producteur : organisme qui publie les données.",
            ],
            True,
        ),
    ]

    for titre, contenus, en_puces in sections:
        pdf.titre_section(titre)
        for c in contenus:
            if en_puces:
                pdf.puce(c)
            else:
                pdf.paragraphe(c)

    pdf.add_page()
    pdf.titre_section("14. Conclusion")
    pdf.paragraphe(
        "L'open data transforme l'information publique en ressource partagée : "
        "accessible, réutilisable et utile pour tous. Elle soutient la transparence, "
        "l'innovation et la confiance dans les institutions."
    )
    pdf.paragraphe(
        "Notre projet illustre ce principe : en quelques lignes de JavaScript, nous "
        "créons un service utile à partir de données officielles gratuites. C'est "
        "l'essence de l'open data : des données publiques qui deviennent des outils "
        "concrets pour les citoyens et les développeurs."
    )
    pdf.titre_section("15. Liens utiles")
    pdf.puce("https://www.data.gouv.fr/")
    pdf.puce("https://geo.api.gouv.fr/")
    pdf.puce("https://data.europa.eu/")

    pdf.output(str(OUT))
    print(f"PDF cree : {OUT}")


if __name__ == "__main__":
    main()
