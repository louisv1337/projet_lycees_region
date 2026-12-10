import matplotlib.pyplot as plt
import pandas as pd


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

    assert len(lycees_idf) > 0

    return lycees_idf


def calcul_ips_moyen_public_prive(df_lycees):
    """Retourne les taux moyen d'IPS pour le public et pour le privé."""
    lycees_public = lycees_region[lycees_region["secteur"] == "public"]
    lycees_prive = lycees_region[lycees_region["secteur"] == "privé sous contrat"]

    ips_prive_moyen = lycees_prive["ips_voie_gt"].mean()
    ips_public_moyen = lycees_public["ips_voie_gt"].mean()

    return ips_public_moyen, ips_prive_moyen


def generer_nuage_de_points_par_secteur(df_lycees):
    """Génère et affiche un nuage de points par secteur."""

    couleurs = {"public": "tab:blue", "privé sous contrat": "tab:orange"}

    for secteur in ["public", "privé sous contrat"]:
        groupe = df_lycees[df_lycees["secteur"] == secteur]
        plt.scatter(
            groupe["ips_voie_gt"],
            groupe["taux_men_total"],
            label=secteur,
            color=couleurs[secteur],
        )

    plt.xlabel("IPS de la voie générale et technologique")
    plt.ylabel("Taux de mentions, en %")
    plt.title("IPS et taux de mentions des lycées d'IDF, bac 2025 (source : DEPP)")
    plt.grid(True)
    plt.legend()
    plt.savefig("figures/nuage-ips-mentions.png")
    plt.show()


def generer_histogramme_ips_par_tranche_et_secteur(df_lycees):
    """Génère l'histogramme des mentions par tranche d'IPS et par secteur."""
    # 2. Taux de mentions moyen par tranche d'IPS et par secteur
    couleurs = {"public": "tab:blue", "privé sous contrat": "tab:orange"}
    bornes = [0, 100, 120, 140, 160, 200]
    noms = ["moins de 100", "110 à 125", "125 à 140", "140 à 160", "plus de 160"]
    df_lycees["tranche"] = pd.cut(df_lycees["ips_voie_gt"], bins=bornes, labels=noms)

    moyennes = df_lycees.groupby(["tranche", "secteur"], observed=False)[
        "taux_men_total"
    ].mean()
    tableau = moyennes.unstack()
    print(tableau.round(1))
    print(df_lycees.groupby(["tranche", "secteur"], observed=False).size().unstack())

    tableau.plot(kind="bar", color=[couleurs[s] for s in tableau.columns])

    ############################################################
    # Ajouter les effectifs dans le graphique (public)
    ############################################################

    FONTSIZE_EFFECTIFS = 8
    ECART_RECTANGLE_EFFECTIF = 2
    COLOR_EFFECTIFS = "black"
    DECALAGE_EFFECTIFS_PRIVES = 0.25

    ips_moyens_publics = tableau["public"].tolist()
    effectifs_public = (
        df_lycees.groupby(["tranche", "secteur"], observed=False)
        .size()
        .unstack()["public"]
        .tolist()
    )

    compteur = 0
    for ips_moyen, effectif in zip(ips_moyens_publics, effectifs_public):
        plt.annotate(
            f"n={effectif}",
            (compteur, ips_moyen + ECART_RECTANGLE_EFFECTIF),
            fontsize=FONTSIZE_EFFECTIFS,
            color=COLOR_EFFECTIFS,
        )
        compteur += 1

    ############################################################
    # Ajouter les effectifs dans le graphique (prive)
    ############################################################
    ips_moyens_prives = tableau["privé sous contrat"].tolist()
    effectifs_prives = (
        df_lycees.groupby(["tranche", "secteur"], observed=False)
        .size()
        .unstack()["privé sous contrat"]
        .tolist()
    )

    compteur = 0
    for ips_moyen, effectif in zip(ips_moyens_prives, effectifs_prives):
        plt.annotate(
            f"n={effectif}",
            (
                compteur - DECALAGE_EFFECTIFS_PRIVES,
                ips_moyen + ECART_RECTANGLE_EFFECTIF,
            ),
            fontsize=FONTSIZE_EFFECTIFS,
            color=COLOR_EFFECTIFS,
        )
        compteur += 1

    plt.xlabel("Tranche d'IPS")
    plt.ylabel("Taux de mentions moyen, en %")
    plt.title("Taux de mentions moyen par tranche d'IPS (source : DEPP)")
    plt.xticks(rotation=0)
    plt.savefig("figures/tranches-ips.png")
    plt.show()


# Lecture des fichiers
lycees_idf = lire_csv_lycees_ips(periode="2024-2025", academie="ILE-DE-FRANCE")
indicateurs_idf = lire_csv_indicateurs(annee=2025, region="ILE-DE-FRANCE")

# Merge
nb_lycees = max(len(lycees_idf["uai"]), len(indicateurs_idf["uai"]))
print("Nombre de lycées avant jointure : ", nb_lycees)
lycees_region = pd.merge(lycees_idf, indicateurs_idf, on="uai")
print("Nombre de lycées après jointure : ", len(lycees_region))

# assert post merge
assert len(lycees_region) > 0
assert len(lycees_region) <= min(len(lycees_idf), len(indicateurs_idf))

lycees_region_par_secteur = lycees_region.groupby("secteur").size()

# Affichage du nombre de lycées
print("\n")
print("De quels lycées parle t-on ?")
print(
    f"Les {len(lycees_region)} lycées généraux et technologiques d'Ile de France, bac 2025 : {lycees_region_par_secteur['privé sous contrat']} privés sous contrat, {lycees_region_par_secteur['public']} publics"
)

# assert de sécurité
# assert len(lycees_region) == 451
# assert lycees_region_par_secteur["privé sous contrat"] == 147

ips_public_moyen, ips_prive_moyen = calcul_ips_moyen_public_prive(lycees_region)


print("\nElèves comparables ?")
print(
    f"IPS moyen : {ips_prive_moyen.round(1)} dans les lycées privés sous contrat, {ips_public_moyen.round(1)} dans les lycées publics"
)

# assert de sécurité
# assert ips_prive_moyen.round(1) == 143.5
# assert ips_public_moyen.round(1) == 113.7

stats_par_secteur = lycees_region.groupby("secteur").agg(
    {
        "uai": "size",
        "taux_men_total": "mean",
        "ips_voie_gt": "mean",
        "va_men_total": "mean",
    }
)
print("\n")
print("Statisques moyennes par secteur :", stats_par_secteur.round(1))

corr_ips_taux_men_region = lycees_region["ips_voie_gt"].corr(
    lycees_region["taux_men_total"]
)
print("\n")
print(
    "Coefficient de corrélation entre l'IPS et le taux de mentions :",
    corr_ips_taux_men_region.round(2),
)

# assert corr_ips_taux_men_region.round(2) == 0.86

generer_nuage_de_points_par_secteur(lycees_region)

generer_histogramme_ips_par_tranche_et_secteur(lycees_region)
