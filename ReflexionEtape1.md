Premierement on a regarder les datas qu'on avait de disponibles

on a parcouru toute les lignes, on a pu apercevoir des premieres donnees eronne/ abberante
Au debut nous avons defini des regles pour chaque column afin de savoir quoi retirer, nous avons ensuite rechercher comment retirer ces elemtns 
dans chaques column, puis une fois tout cela acheve nous avons essaye d'optimiser pour n'avoir q'une boucle qui supproime toute valeurs du meme 
type en simultanme.

Nous avons deliberement mis en float tout chiffre du document meme les valeurs qui reprensentent uniquement des integer par soucis de coherence, tout de meme, nous notons des valeurs suspicieutse comme des nombre de train a 1.5 ce qui est impossible, nous allons continue et observe si clea pose un probleme majeurs ou si nous pouvons simpelemtn y remedie sans supprimer tout la liste


D'apres le sujet nous devions faire des feature engineering, apres avoir analyser l'ensemble des donnes nous avons conclus que vnous pouvions ajouter les deux gares sous le meme noms 'gares' pour permettre de connaitre la gare de depart et d'arrive dns la meme column, cela nous permettra d'assembler plus facilement pour la suite les gares.
Au vu des datas dans le reste des columns,, pour le moment il ne nous semble pas necessaire de combiner d'avantage differentes informations.



A la suite de l'etape 2 nous avons appliquer d'autres regles, toutes les Gares sont ecritent en majuscule et les gares vides ou  egale a 0 sont retire.