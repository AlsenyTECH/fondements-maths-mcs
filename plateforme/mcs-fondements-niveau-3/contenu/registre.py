from moteur.registre import Etape as E, Partie

PARTIES = [
    Partie(1, 'Bienvenue', "", [
        E('depart', 'Ce niveau en bref', None, "", statut="publie", acces='public'),
    ], cle='introduction'),
    Partie(2, 'Extensions de corps', "", [
        E('ext-degre', 'Extensions, degré, multiplicativité', 45, "", statut="publie", acces='inscrit'),
        E('ext-algebrique', 'Éléments algébriques, polynôme minimal', 50, "", statut="publie", acces='inscrit'),
        E('ext-decomposition', 'Corps de rupture et de décomposition', 50, "", statut="publie", acces='inscrit'),
        E('ext-galois', 'Notions de théorie de Galois', 55, "", statut="publie", acces='inscrit'),
    ], cle='extensions-de-corps'),
    Partie(3, 'Corps finis', "", [
        E('cf-existence', 'Existence et unicité de 𝔽q', 50, "", statut="publie", acces='inscrit'),
        E('cf-construction', 'Construction et sous-corps de 𝔽q', 50, "", statut="publie", acces='inscrit'),
        E('cf-cyclique', 'Cyclicité de 𝔽q* et éléments primitifs', 45, "", statut="publie", acces='inscrit'),
        E('cf-frobenius', 'Frobenius, trace, norme, factorisation', 55, "", statut="publie", acces='inscrit'),
        E('cf-gauss', 'Caractères et sommes de Gauss', 60, "", statut="publie", acces='inscrit'),
    ], cle='corps-finis'),
]
