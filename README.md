# Projet IPS
Ce projet du bief_06_bis vise à analyser la demande de la question suivante :
<br/><br/>
Dans la région d'**Ile de France**, sur la période scolaire se terminant en **2025**, les lycées privés font-ils mieux que les lycées publics ?

## Les données
Les données sont à copier dans le dossier `/data`.

- `data/fr-en-indicateurs-de-resultat-des-lycees-gt_v2.csv` contient plusieurs indicateurs comme le taux de réussite et de mention pour chaque lycée français, source (DEPP, data.education.gouv.fr), licence (Licence Ouverte 2.0).

- `data/fr-en-ips-lycees-ap2023.csv` contient les données IPS pour les lycées français,source (DEPP, data.education.gouv.fr), licence (Licence Ouverte 2.0).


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
