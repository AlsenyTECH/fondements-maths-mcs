from moteur.registre import Etape as E, Partie

PARTIES = [
    Partie(1, 'Bienvenue', "", [
        E('depart', 'Ce niveau en bref', None, "", statut="publie", acces='public'),
    ], cle='introduction'),
    Partie(2, 'Anneaux et idéaux', "", [
        E('ann-base', 'Anneaux, morphismes, unités', 45, "", statut="publie", acces='inscrit'),
        E('ann-ideaux', 'Idéaux et anneaux quotients', 55, "", statut="publie", acces='inscrit'),
        E('ann-premiers-max', 'Idéaux premiers et maximaux', 50, "", statut="publie", acces='inscrit'),
        E('ann-euclidiens', 'Euclidien ⊂ principal ⊂ factoriel', 55, "", statut="publie", acces='inscrit'),
        E('ann-chinois', 'Le théorème chinois dans un anneau', 40, "", statut="publie", acces='inscrit'),
    ], cle='anneaux-et-ideaux'),
    Partie(3, 'Polynômes', "", [
        E('poly-division', 'K[X] : division euclidienne, PGCD', 45, "", statut="publie", acces='inscrit'),
        E('poly-irreductible', "Irréductibilité, critère d'Eisenstein", 50, "", statut="publie", acces='inscrit'),
        E('poly-quotient', 'Les quotients K[X]/(P)', 50, "", statut="publie", acces='inscrit'),
    ], cle='polynomes'),
    Partie(4, 'Modules', "", [
        E('mod-base', 'Modules, sous-modules, morphismes', 50, "", statut="publie", acces='inscrit'),
        E('mod-libres', 'Modules libres, de type fini, torsion', 50, "", statut="publie", acces='inscrit'),
        E('mod-structure', 'Modules sur un anneau principal', 60, "", statut="publie", acces='inscrit'),
        E('mod-noetherien', 'Anneaux et modules noethériens', 45, "", statut="publie", acces='inscrit'),
        E('mod-exactes', 'Suites exactes, Hom et suites scindées', 55, "", statut="publie", acces='inscrit'),
        E('mod-projectifs', 'Modules projectifs et injectifs', 50, "", statut="publie", acces='inscrit'),
        E('mod-artiniens', 'Modules simples, artiniens, longueur', 60, "", statut="publie", acces='inscrit'),
        E('mod-nakayama', 'Anneaux locaux et lemme de Nakayama', 50, "", statut="publie", acces='inscrit'),
        E('mod-fitting', 'Endomorphismes, Fitting et Krull-Schmidt', 60, "", statut="publie", acces='inscrit'),
        E('mod-kx', 'Un endomorphisme vu comme K[X]-module', 55, "", statut="publie", acces='inscrit'),
    ], cle='modules'),
    Partie(5, 'Statistique', "", [
        E('stat-echantillon', 'Échantillonnage et estimateurs', 45, "", statut="publie", acces='inscrit'),
        E('stat-lois', 'Lois du khi-deux, de Student et de Fisher', 50, "", statut="publie", acces='inscrit'),
        E('stat-estimation', 'Estimation et maximum de vraisemblance', 55, "", statut="publie", acces='inscrit'),
        E('stat-ic', 'Intervalles de confiance', 45, "", statut="publie", acces='inscrit'),
        E('stat-tests', "Tests d'hypothèses", 55, "", statut="publie", acces='inscrit'),
        E('stat-khi2', "Test du khi-deux et tests d'aléa", 50, "", statut="publie", acces='inscrit'),
    ], cle='statistique'),
]
