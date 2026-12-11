# Projet IPS
**Ce projet du bief_06_bis vise à analyser la demande de la question suivante :**
<br/><br/>
Dans la région d'**Ile de France**, sur la période scolaire se terminant en **2025**, les lycées privés font-ils mieux que les lycées publics ?

**De quels lycées parle-t-on ?**

Les 451 lycées généraux et technologiques d'Ile de France, bac 2025 : 147 privés sous contrat, 304 publics

**Definition de "faire mieux" ?**

Taux de mention entre les lycées et valeur ajoutée (écart entre le résultat observé et le résultat attendu compte tenu des élèves accueillis)

**Elèves comparables ?**

Pour comparer les élèves, utilisation de l'indicateur IPS qui est l'Indice de Position Sociale calculé par la Direction de l’Évaluation, de la Prospective et de la Performance (DEPP)

IPS moyen : 143.5 dans les lycées privés sous contrat, 113.7 dans les lycées publics


## Les données
Les données sont à copier dans le dossier `/data`.

- `data/fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv` contient plusieurs indicateurs comme le taux de réussite et de mention pour chaque lycée français, source (DEPP, data.education.gouv.fr), licence (Licence Ouverte 2.0).

- `data/fr-en-ips-lycees-ap2023.csv` contient les données IPS pour les lycées français,source (DEPP, data.education.gouv.fr), licence (Licence Ouverte 2.0).

Fichier 'fr-en-indicateurs-de-resultat-des-lycees-gt_v2' nombre de valeurs manquantes pour chaque colonne :<br/>
|                |   0 |
|:---------------|----:|
| annee          |   0 |
| uai            |   0 |
| code_region    |   0 |
| libelle_region |   0 |
| taux_men_total |   0 |
| va_men_total   | 139 |

Fichier 'fr-en-ips-lycees-ap2023' nombre de valeurs manquantes pour chaque colonne :<br/>
|                     |    0 |
|:--------------------|-----:|
| rentree_scolaire    |    0 |
| code_region         |    0 |
| code_region_insee   |    0 |
| region_academique   |    0 |
| code_academie       |    0 |
| academie            |    0 |
| code_du_departement |    0 |
| departement         |    0 |
| uai                 |    0 |
| secteur             |    0 |
| type_de_lycee       |    0 |
| ips_voie_gt         | 1148 |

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
En Ile de France, pour le bac de 2025, l'analyse est faite sur **451*** lycées généraux et technologiques d'Ile de France :<br/>

| secteur            | Nombre |
|:-------------------|-------:|
| privé sous contrat |    147 |
| public             |    304 |

*Exclusion des lycées sans IPS, taux de mention ou de valeur ajoutée

En dessous de **100 IPS**, les lycées publics sont uniquement représentés. Les lycées publics sont majoritaires en nombre jusqu'à la tranche 120/140 IPS incluse. A partir de la tranche **140 IPS**, il y a un nombre plus elevé de lycées privés sous contrat par rapport aux lycées publics :<br/>
 ![nuage_ips_taux_men](figures/nuage-ips-mentions.png)


Le coefficient de corrélation entre l'IPS et le taux de mentions est de **0,86**, lorsque l'IPS moyen augmente, le taux de mention moyen augmente également.

Le taux de mention moyen des lycées privés sous contrat est de **81,6%** pour un IPS moyen de **143,5** contre
 **51,6%** dans le public pour un IPS moyen de **113,7**. Cet écart se réduit lorsque la valeur des tranches d'IPS augmente :<br/>
 ![tranche_ips](figures/tranches-ips.png)

La valeur ajoutée moyenne est positive pour les lycées privés (**1,8**), et négative pour le public (**-2,7**)