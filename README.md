 # ~ ~ Readme du projet Tardis  ~ ~


Le but du projet : Nous sommes engage par la SNCF pour comprendre et resoudre les problemes de reatrds sur les lignes de train dans la France, comme un Data Analyste.
Pour cela nous devons produire un Dashbord booster avec un model d'IA que nous produisons afin de permettre aux utilisateurs d'avoir des informations et de mieux predire les retards et chemins plus avantageux pour eux.


 Le projet Tardis se regroupe en deux partie principales, un model d'IA ainsi qu'un notebook contenant diverse informations.



Production:
    - requirement.txt -> Ce fichier regroupe toute les depandances utilise tout au long du projet
    - cleaned_dataset.csv -> Ce fichier contient tout le dataset (CSV) traite, nettoyer et epure de toute abberance
    - tardis_eda.ipynb -> Fichier notebook, rendu principale du projet, il contient plusieurs parties. 
    Le nettoyage du CSV, l'explorations de posibilites, la mises en forme visuel pour observer les informations ainsi que des features d'ingenering
    - tardis_model.ipynb -> Ce fichier contient tout l'entrainement et l'execution de l'entrainement de l'IA ainsi que ca logique
    - model.pkl or model.joblib -> Ce fichier est l'IA entrainer apres execution

