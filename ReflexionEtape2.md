Pour l'etape 2 nous devons generer plusieurs graphiques pou diverss fin, pour comprendre et analyser toute les donnees fourni ainsi que pour avoir une idee de ou les retards se situent et comment les adapter pour entrainer notre model.

Premierement nous nous sommes pencher sur la visualissation globale des donnees de tout notre csv nettoye. Nous avons decouper en 3 categories, les nombres, les moyennes ainsi que les pourcentages (nousn faisons abstraction des commentaires).
Nous realisons donc 1 graphique dit `camembert` pour visualiser les donnes pourcentage qui font 100% une fois tous additionnes.
Un graphique representant les nombres uniques, comme le nombres de circulations prevues, le retardmdes trains, ...
Et enfin un dernier graphique reprensentant les moyennes disponible dans le csv, comme les retards moyen des trains ou encore le temps moyen de trajet.

Toute ses donnes nous permettent de mieux visualiser les donnees.


Apres cela nous nous somems pencher sur des comparaions et corealisations pour comprendre les points a ameliorer pour ameliorer les retards et entrainer notre model efficacement.


Pour pouvoir faire une visualisation de comparaison, nous avons voulu faire deux graphiques qui compare le nombre de train par gare avec le nombre de train en retard pour la gare de départ et celle d'arrivée. 

Au départ, nous avions fait deux graphiques pour chaque étape, grâce à un .plot. Un montrait tous les trains pour la gare d'arrivée et un autre montrait tous les trains en retard pour la gare d'arrivée. Et idem pour les gares de départ

Nous nous sommes ensuite dit que faire un seul graphique pour les gares de départ et un autre pour les gares d'arrivée serai beaucoup plus visuel et facile de compréhension. Nous avons donc utilisé un .barplot et .melt qui permet d'assemblé deux colonne pour avoir un grpahique avec deux barres pour chaque gares, représentant l'ensemble des trains de cette gares et les trains en retard de cette gare.

Cette comparaison nous est utile pour pouvoir, par la suite, utiliser les données plus facilement et les plus efficaces pour entraîner notre model. 
