# Projet IPS
**Ce projet du bief_06_bis vise à analyser la demande de la question suivante :**
<br/><br/>
Dans la région d'**Ile de France**, sur la période scolaire se terminant en **2025**, les lycées privés font-ils mieux que les lycées publics ?

**De quels lycées parle-t-on ?**

Les 451 lycées généraux et technologiques du d'Ile de France, bac 2025 : 147 privés sous contrat, 304 publics

**Definition de "faire mieux" ?**

Taux de mention entre les lycées et valeur ajoutée (écart entre le résultat observé et le résultat attendu compte tenu des élèves accueillis)

**Elèves comparables ?**

Pour comparer les élèves, utilisation de l'indicateur IPS qui est l'Indice de Position Sociale calculé par la Direction de l’Évaluation, de la Prospective et de la Performance (DEPP)

IPS moyen : 143.5 dans les lycées privés sous contrat, 113.7 dans les lycées publics


## Les données
Les données sont à copier dans le dossier `/data`.

- `data/fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv` contient plusieurs indicateurs comme le taux de réussite et de mention pour chaque lycée français, source (DEPP, data.education.gouv.fr), licence (Licence Ouverte 2.0).

- `data/fr-en-ips-lycees-ap2023.csv` contient les données IPS pour les lycées français,source (DEPP, data.education.gouv.fr), licence (Licence Ouverte 2.0). 

Pour les lycées d'Ile de France, en 2025, nombre de valeurs manquantes pour :<br/>
`ips_voie_gt` : 1148
`taux_men_total` : 0
`va_men_total` : 139

## Installer    
Avec uv :
```python
uv venv
uv pip install -r .\requirements.txt
```


## Lancer
```python
uv run python main.py
```

Le projet génère deux graphiques qui seront exportés dans `figures/`. <br/>
`figures/nuage-ips-mentions.png`<br/>
`figures/tranches-ips.png`<br/>


## Résultats
