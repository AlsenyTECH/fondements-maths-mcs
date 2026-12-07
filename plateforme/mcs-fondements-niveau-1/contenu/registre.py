from moteur.registre import Etape as E, Partie

PARTIES = [
    Partie(1, 'Bienvenue', "", [
        E('depart', 'Ce niveau en bref', None, "", statut="publie", acces='public'),
    ], cle='introduction'),
    Partie(2, 'Arithmétique de ℤ', "", [
        E('arith-euclide', "Divisibilité, PGCD, algorithme d'Euclide", 40, "", statut="publie", acces='inscrit'),
        E('arith-bezout', "Bézout et l'algorithme d'Euclide étendu", 45, "", statut="publie", acces='inscrit'),
        E('arith-congruences', "Congruences et l'anneau ℤ/nℤ", 45, "", statut="publie", acces='inscrit'),
        E('arith-chinois', 'Le théorème chinois des restes', 45, "", statut="publie", acces='inscrit'),
        E('arith-euler', "(ℤ/nℤ)*, indicatrice d'Euler, Fermat", 50, "", statut="publie", acces='inscrit'),
        E('arith-premiers', 'Nombres premiers et tests de primalité', 50, "", statut="publie", acces='inscrit'),
        E('arith-residus', 'Résidus quadratiques, Legendre, Jacobi', 50, "", statut="publie", acces='inscrit'),
    ], cle='arithmetique-de-z'),
    Partie(3, 'Groupes', "", [
        E('grp-base', "Groupes, sous-groupes, ordre d'un élément", 45, "", statut="publie", acces='inscrit'),
        E('grp-lagrange', 'Le théorème de Lagrange', 40, "", statut="publie", acces='inscrit'),
        E('grp-cycliques', 'Groupes cycliques et générateurs', 50, "", statut="publie", acces='inscrit'),
        E('grp-morphismes', 'Morphismes, sous-groupes distingués, quotients', 50, "", statut="publie", acces='inscrit'),
        E('grp-isomorphismes', "Les théorèmes d'isomorphisme", 45, "", statut="publie", acces='inscrit'),
        E('grp-abeliens', 'Structure des groupes abéliens finis', 50, "", statut="publie", acces='inscrit'),
    ], cle='groupes'),
    Partie(4, 'Algèbre linéaire', "", [
        E('lin-ev', 'Espaces vectoriels, bases, dimension', 45, "", statut="publie", acces='inscrit'),
        E('lin-matrices', 'Matrices, rang, pivot de Gauss', 45, "", statut="publie", acces='inscrit'),
        E('lin-dualite', 'Dualité et orthogonalité', 45, "", statut="publie", acces='inscrit'),
        E('lin-reduction', 'Réduction, polynôme minimal', 50, "", statut="publie", acces='inscrit'),
    ], cle='algebre-lineaire'),
    Partie(5, 'Probabilités', "", [
        E('proba-espaces', 'Espaces probabilisés et tribus', 50, "", statut="publie", acces='inscrit'),
        E('proba-bayes', 'Conditionnement et formule de Bayes', 45, "", statut="publie", acces='inscrit'),
        E('proba-va', 'Variables aléatoires et lois', 50, "", statut="publie", acces='inscrit'),
        E('proba-esperance', 'Espérance, variance, inégalités de concentration', 55, "", statut="publie", acces='inscrit'),
        E('proba-independance', 'Indépendance et lemmes de Borel-Cantelli', 50, "", statut="publie", acces='inscrit'),
        E('proba-tcl', 'Lois des grands nombres et théorème central limite', 60, "", statut="publie", acces='inscrit'),
    ], cle='probabilites'),
]
