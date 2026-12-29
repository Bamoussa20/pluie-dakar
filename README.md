# Va-t-il pleuvoir demain à Dakar ?

Application qui estime le risque de pluie (au moins 1 mm) pour le lendemain.

## Lancer le projet
Développé avec Python 3.14.

    python -m pip install -r requirements.txt
    python -m streamlit run app.py

## Données
Open-Meteo (https://open-meteo.com), 2015-2025, licence CC BY 4.0.
Estimations issues de modèles météo.

## Méthode
- Régression logistique avec 7 variables, dont la saison des pluies
- Seuil d'alerte à 20 %, choisi sur 2021-2022
- Apprentissage final sur 2015-2022, test sur 2023-2025

## Résultats sur le test
| Modèle | Rappel | Précision |
|---|---|---|
| Toujours « pas de pluie » | 0.00 | aucune alerte |
| k-NN (6 variables) | 0.24 | 0.65 |
| Régression logistique + saison | 0.62 | 0.44 |

Le modèle détecte environ 6 jours de pluie sur 10,
mais plus d'une alerte sur deux est fausse.

## Limites
Ne pas utiliser pour des décisions importantes.

## Pistes d'amélioration
Essayer d'autres modèles et ajouter la météo des jours précédents.