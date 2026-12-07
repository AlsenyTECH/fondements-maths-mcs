from moteur.registre import Etape as E, Partie

PARTIES = [
    Partie(1, 'Bienvenue', "", [
        E('depart', 'Ce niveau en bref', None, "", statut="publie", acces='public'),
    ], cle='introduction'),
    Partie(2, 'Langage et preuves', "", [
        E('log-quantif', 'Logique, quantificateurs, négation', 35, "", statut="publie", acces='inscrit'),
        E('preuves', 'Les quatre techniques de preuve', 40, "", statut="publie", acces='inscrit'),
        E('ensembles', 'Ensembles, applications, cardinaux', 35, "", statut="publie", acces='inscrit'),
        E('quotients', "Relations d'équivalence et quotients", 45, "", statut="publie", acces='inscrit'),
        E('denombrement', 'Dénombrement et probabilités discrètes', 40, "", statut="publie", acces='inscrit'),
    ], cle='langage-et-preuves'),
]
