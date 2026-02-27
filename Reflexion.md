# Tardis_Eda

## Nettoyage des données
Premièrement, nous avons regardé les datas que l'on avait à notre disposition. Après avoir parcouru un bon moment le fichier, nous avions déjà pu appercevoir un bon nombre de données qui étaient éronnées, aberrantes ou tout simplement vide

Par la suite, nous avons commencé à réfléchir pour définir les premières règles qui nous permettraient de nettoyer ces données pour pouvoir plus simplement les exploitées pour notre modèle d'IA.
Avant de réfléchir précisément sur quoi retirer dans cette masse de données, ils nous a fallu d'abord savoir comment bien enlever chaques données de manière efficace et non radicale. Notre première idée a été de faire colonne par colonne ce qui à fini par rendre quelque chose de très long et extrèmement répétitif, ce qui nous à par la suite amenés à ajouté un boucle qui divise par 10 la taille des conditions ce qui optimise et rend plus facile la compréhension de notre code grâce à cette meilleure visibilité.

#### Pour ce qui est des éléments principaux :
1. Nous avons mis en float tous les chiffres du documents, même les valeurs qui étaient représentées par des integers, par soucis de cohérence et de compatibilité, nous avons quand même pu appercevoir des valeurs suspicieuses comme le nombre de trains à 1.5 ce qui est on le rappelle, impossible. Malgré tout nous decidons de laisser ces valeurs qui sont tout de même par complétement aberrantes en se disant que ces valeurs ne négligerai pas trop les résultats et les prédictions de l'IA, mais nous restons quand même vigilants à ces données pour un potentiel changement dans le futur.

2. Nous avons formatté de nombreuses comme celle des dates qui possédait différents modèles d'affichage de dates, nous avons donc uniformisé tout ceci sous le format de : <b>"Year-month"</b>. <br>
Nous Nous sommes aussi occupés des gares qui avait différent format. Certaines gares était en minuscule, d'autre en majuscules. Une même gare qui possédait <b>"Saint"</b> dans son nom apparaissait de différente façon comme <b>"SAINT"</b> ... ou <b>"ST"</b>  ... Nous avons donc tout uniformisé en mettant tous les noms de gares en majuscules et remplacé <b>"ST"</b> par <b>"SAINT"</b>

3. Et enfin nous avons enlevé les valeurs aberrantes dans certaines colonnes comme <b>"Durée moyenne du trajet"</b> ou <b>"Retard moyen de tous les trains au départ/ à l'arrivée"</b>. En effet certaines valeurs dans ces colonnes étaient inférieures ou égales à 0 ce qui n'est pas possible.


D'autres élément moins importants mais nécessaire ont été fait en même temps ou rajoutés tout au long du projet pour affinés au mieux le modèle de l'IA, qui pouvait être embété par des détails oubliés

## Première exploitation des données
Après avoir fait un gros premier nettoyage, nous avons vu qu'il fallait regarder pour ajouter une "feature engineering". Cela veut dire qu'il va falloir prendre certaines infos et données, puis venir créer ou bien modifier celles-ci pour obtenir des infos plus précise, ou juste les liées entre elles. En bref, utiliser une première fois nos nouvelles infos de manière ingénieuse pour pouvoir, par la suite, encore mieux les exploitées. 

Nous avons donc choisi de réunir les gares de départ et d'arrivée pour pouvoir créer une nouvelle colonne "Gares" symbolisant les trajets. Cet ajout nous servira par la suite pour nous faire gagner du temps dans l'exploitation des données. En effet, au lieu de venir corréler deux colonnes entre elles et avec les autres, nous regardons simplement une colonne, et cela nous permettra de regrouper les infos par trajet, ce qui simplifie la visualisation des différents paramètres.

## Visualisation de ces données

Malgré nos simplification, ces données nous paraissent tout de même très flou et assez complexes à exploiter simplement en les regardant. Il faudrai improvisés et devoir tenter énormément de choses pour notre modèles d'IA ce qui ne va pas être intéressant en terme de temps et d'efficacité. Il va donc d'abord falloir faire une première visualisation de ces données.  

### Graphiques globales
Nous allons donc réaliser plusieurs graphiques afin d'utiliser chaque données afin de mieux comprendre chacune d'entre elles et de pouvoir trouver des corrélation entre elles qui nous seront donc très utiles pour l'IA

Nous avons commencé par séparer notre fichier avec les données en trois catégories : les nombres, les moyennes ainsi que les pourcentages. 
Notre but premier a vraiment été de nous pencher sur la visualisation globale des données.
Nous réalisons donc un graphique en "camembert" pour visualiser les différents pourcentages des causes de retard des trains. Nous apprenons donc que les causes les plus fréquentes sont les causes d'infrastructures et celles liées à des causes externes, on voit que la gares en elles même et les passagers ne sont pas liés à la majeur parties des retards.

Ensuite, nous avons fait un deuxième graphique representant les nombres uniques; comme le nombre de train annulés, le retard des trains etc.
Grâce à celui-ci, nous voyons que le nombre de trains en retard au départ est la statistiques la plus élévées avec pas loin de 750 000 trains.

Enfin, un dernier graphique reprensente les moyennes, comme les retards moyen des trains ou encore le temps moyen de trajet. Celui-ci nous montre que le "retard moyen des trains en retard à l'arrivée est celui le plus élévés.

### Graphiques de comparaisons et de corrélations

Nous nous sommes ensuite penchés sur des comparaions et des corrélations pour comprendre les points qui pouvaient êter liées pour ameliorer l'efficacité des trajets, baisser les temps de retards et entrainer notre modèle efficacement.

Pour pouvoir faire une visualisation de comparaison, nous avons voulu faire deux graphiques qui compare le nombre de train par gare avec le nombre de train en retard pour la gare de départ et celle d'arrivée. 

Au départ, nous avions fait deux graphiques pour chaque étape, grâce à un .plot. L'un montrait tous les trains pour la gare d'arrivée et l'autre montrait tous les trains en retard pour la gare d'arrivée. Et idem pour les gares de départ

Nous nous sommes ensuite dit que faire un seul graphique pour les gares de départ et un autre pour les gares d'arrivée serai beaucoup plus visuel et facile de compréhension. Nous avons donc utilisé un .barplot et .melt qui permet d'assembler deux colonnes pour avoir un graphique avec deux barres pour chaques gares, représentant l'ensemble des trains de cette gares et les trains en retard de cette gare.

Cette comparaison nous est utile pour pouvoir, par la suite, utiliser les données plus facilement et les plus efficaces pour entraîner notre modèle. 

Nous avons enfin souhaiter visualiser les principales causes de retard des trains et déterminer si toutes les gares sont confrontées aux mêmes types de retards.

Ce graphique permet non seulement de voir le nombre de retards, mais aussi de les répartir par gare. Il permet ainsi d’identifier les catégories de retards les plus fréquentes dans chaques gares.

Par exemple, nous constatons que certaines gares sont plus sujet aux problèmes liés aux voyageurs que d’autres. Cela suggère que la gare X, par exemple, est plus fréquemment confrontée à un type de retard spécifique que la gare Y.

# Tardis_modèle

## Fusion du dataframe

Grâce à ces graphiques, nous avons pu savoir comment trier de manière efficaces nos données. La première étape pour faire notre modèle d'IA à donc été de recréer un nouveau fichier avec toutes les données mais cette fois ci de manière ordonnées.
On a donc tous les données qui sont groupées de cette manioère : ["Gares", "Gare de départ", "Gare d'arrivée", "Service", "Date"]
Toutes les infos liées à tout ceci sont soit additionées, soit on récupère leur moyenne etc.

## Création du modèle 

Après avoir enfin un dataframe concluant, il nous est enfin temps de s'occuper du modèle d'IA qui va utiliser ces données.

### Variables : 

Pour bien commencer, il nous a fallu s'occuper d'initialiser toute les variables qui nous seront nécessaire pour la suite du modèle. On a par exemple X qui prend comme valeur toutes les colonnes du fichier.
Ou encore y qui prend comme valeur l'élément que nous voulons prédire.

### Initialisation du modèle

En utilisant nos variables X et y, nous allons initialiser et entrainer  le modèle. Nous allons d'ailleurs utiliser un modèle de type LinearRegression.

### Amélioration du modèle

Enfin, pour améliorer le modèle, nous allons utiliser les différentes données récupérer grâce à l'entrainement que nous lui avons fait faire. Grâce à tous ceci, nous pouvons récupérer les erreurs de calibrages, les différences de résultat entre ce qu'on voudrait et ce que le modèle réussi à avoir. Cela nous permet de calibrer le modèle et de régler les données pour en enlever si certaines font complétement vriller l'IA.

# Tardis_Dashboard

## Graphiques

Pour terminer ce projet, nous devons afficher toute nos données que nous avons réussi à obtenir sur un dashboard à l'aide de Streamlit. Nous avons commencer par remettre nos différent graphiques que nous avions fait pour pouvoir visualiser les diffrentes données.

## Interfaces predictions

Enfin pour une vrai utilisation des données et une vrai interaction. Nous avons fait une carte ou nous pouvons selectionner un trajet, ce qui nous affiche celui-ci ainsi que les informations liées à celui-ci, comme le temps de trajet moyen, les potentiels retards etc.