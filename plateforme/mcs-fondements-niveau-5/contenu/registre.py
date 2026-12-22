from moteur.registre import Etape as E, Partie

PARTIES = [
    Partie(1, 'Bienvenue', "", [
        E('depart', 'Ce niveau en bref', None, "", statut="publie", acces='public'),
    ], cle='introduction'),
    Partie(2, 'Les maths de la programmation', "", [
        E('prog-entiers', 'Entiers machine : calculer modulo 2ⁿ', 45, "", statut="publie", acces='inscrit'),
        E('prog-bool', 'Algèbre de Boole, XOR et masques', 45, "", statut="publie", acces='inscrit'),
        E('prog-flottants', "Virgule flottante et erreurs d'arrondi", 45, "", statut="publie", acces='inscrit'),
        E('prog-grands-entiers', 'Grands entiers : Karatsuba, Montgomery', 60, "", statut="publie", acces='inscrit'),
        E('prog-hachage', 'Tables de hachage et collisions', 45, "", statut="publie", acces='inscrit'),
        E('prog-alea', 'Générateurs : congruentiels, LFSR, cryptographiques', 55, "", statut="publie", acces='inscrit'),
    ], cle='les-maths-de-la-programmation'),
    Partie(3, 'Les maths de la cryptographie appliquée', "", [
        E('app-classiques', 'César, affine, Vigenère, Hill', 50, "", statut="publie", acces='inscrit'),
        E('app-frequences', 'Fréquences, Kasiski, indice de coïncidence', 50, "", statut="publie", acces='inscrit'),
        E('app-blocs', 'Feistel, DES et modes opératoires', 55, "", statut="publie", acces='inscrit'),
        E('app-aes', 'AES recalculé à la main dans 𝔽₂₅₆', 60, "", statut="publie", acces='inscrit'),
        E('app-hachage', 'Hachage cryptographique et anniversaires', 55, "", statut="publie", acces='inscrit'),
        E('app-rsa', 'RSA complet : clés, CRT, bourrage, signature', 60, "", statut="publie", acces='inscrit'),
        E('app-dh', 'Diffie-Hellman, premiers sûrs et groupes standard', 55, "", statut="publie", acces='inscrit'),
        E('app-signatures', 'ElGamal, DSA et ECDSA', 60, "", statut="publie", acces='inscrit'),
    ], cle='les-maths-de-la-cryptographie-appliquee'),
    Partie(4, 'Les maths du réseau et de Linux', "", [
        E('net-adresses', 'Adresses IP, masques et sous-réseaux', 40, "", statut="publie", acces='inscrit'),
        E('net-crc', 'Sommes de contrôle et CRC', 50, "", statut="publie", acces='inscrit'),
        E('net-graphes', 'Graphes, plus courts chemins, arbres couvrants', 60, "", statut="publie", acces='inscrit'),
        E('net-files', "Processus de Poisson et files d'attente", 55, "", statut="publie", acces='inscrit'),
        E('net-droits', "Relations d'ordre, treillis et contrôle d'accès", 45, "", statut="publie", acces='inscrit'),
        E('net-motsdepasse', 'Mots de passe : entropie, force brute et sel', 45, "", statut="publie", acces='inscrit'),
        E('net-detection', "Détection d'intrusion : Bayes et courbe ROC", 50, "", statut="publie", acces='inscrit'),
    ], cle='les-maths-du-reseau-et-de-linux'),
]
