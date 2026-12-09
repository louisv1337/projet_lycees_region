import pandas as pd

# import matplotlib.pyplot as plt


def lire_csv_indicateurs(annee=2025, region="ILE-DE-FRANCE"):
    """Renvoie le fichier csv des indicateurs pour une année et une région."""

    indicateurs = pd.read_csv(
        "data/fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv",
        sep=";",
        usecols=[
            "uai",
            "taux_men_total",
            "va_men_total",
            "annee",
            "code_region",
            "libelle_region",
        ],
        dtype={"uai": str},
    )

    mask_annee = indicateurs["annee"] == annee
    indicateurs = indicateurs[mask_annee]
    # print(len(indicateurs))
    print(
        f"\nFichier 'fr-en-indicateurs-de-resultat-des-lycees-gt_v2' nombre de valeurs manquantes pour chaque colonne :\n{indicateurs.isna().sum().to_string()}\n"
    )
    indicateurs = indicateurs.dropna(subset=["taux_men_total", "va_men_total"])

    mask_idf_region = indicateurs["libelle_region"] == region
    indicateurs_idf = indicateurs[mask_idf_region]
    print("Nb lignes fichier indicateur", len(indicateurs_idf))
    assert len(indicateurs_idf) > 0

    return indicateurs_idf


def lire_csv_lycees_ips(periode="2024-2025", academie="ILE-DE-FRANCE"):
    """Renvoie le fichier csv des lycées IPS pour une année et une région académique."""
    lycees = pd.read_csv(
        "data/fr-en-ips-lycees-ap2023.csv",
        sep=";",
        dtype={"uai": str},
        usecols=[
            "rentree_scolaire",
            "code_region",
            "code_region_insee",
            "region_academique",
            "code_academie",
            "academie",
            "code_du_departement",
            "departement",
            "uai",
            "secteur",
            "type_de_lycee",
            "ips_voie_gt",
        ],
    )

    mask_annee = lycees["rentree_scolaire"] == periode
    lycees = lycees[mask_annee]

    print(
        f"\nFichier 'fr-en-ips-lycees-ap2023' nombre de valeurs manquantes pour chaque colonne :\n{lycees.isna().sum().to_string()}\n"
    )
    lycees = lycees.dropna(subset=["ips_voie_gt"])

    mask_idf_academie = lycees["region_academique"] == academie
    lycees_idf = lycees[mask_idf_academie]

    print("Nb lignes fichier IPS", len(lycees_idf))

    assert len(lycees_idf) > 0

    return lycees_idf


# Lecture des fichiers
lycees_idf = lire_csv_lycees_ips(periode="2024-2025", academie="ILE-DE-FRANCE")

indicateurs_idf = lire_csv_indicateurs(annee=2025, region="ILE-DE-FRANCE")

# Merge
nb_lycees = max(len(lycees_idf["uai"]), len(indicateurs_idf["uai"]))
print("Nombre de lycées avant jointure : ", nb_lycees)
lycees_indicateurs_idf = pd.merge(lycees_idf, indicateurs_idf, on="uai")
print("Nombre de lycées après jointure : ", len(lycees_indicateurs_idf))

# assert post merge
assert len(lycees_indicateurs_idf) > 0
assert len(lycees_indicateurs_idf) <= min(len(lycees_idf), len(indicateurs_idf))

lycees_indicateur_idf_par_secteur = lycees_indicateurs_idf.groupby("secteur").size()

print("De quels lycées parle t-on ?")
print(
    f"Les {len(lycees_indicateurs_idf)} lycées généraux et technologiques du d'Ile de France, bac 2025 : {lycees_indicateur_idf_par_secteur['privé sous contrat']} privés sous contrat, {lycees_indicateur_idf_par_secteur['public']} publics"
)

lycees_public = lycees_indicateurs_idf[lycees_indicateurs_idf["secteur"] == "public"]
lycees_prive = lycees_indicateurs_idf[
    lycees_indicateurs_idf["secteur"] == "privé sous contrat"
]

print("\nElèves comparables ?")
print(
    f"IPS moyen : {lycees_prive['ips_voie_gt'].mean().round(1)} dans les lycées privés sous contrat, {lycees_public['ips_voie_gt'].mean().round(1)} dans les lycées publics"
)
