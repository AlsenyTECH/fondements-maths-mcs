# Du master au parcours

Ce parcours contient **toutes les mathématiques du master**, y compris celles qu'utilisent la programmation,
la cryptographie appliquée, le réseau et Linux. Il n'enseigne pas les outils : il démontre et calcule ce
qu'ils font. Les documents des enseignants ne sont pas reproduits ; les exercices sont reformulés.

## TD Théorie des modules (M1, 2026-2027)

| Exercices du TD | Nœuds |
|---|---|
| 1, 2, 3 | `mod-base`, `mod-libres` (torsion), `mod-kx` (1.3 et 1.4) |
| 4, 5 | `mod-exactes` |
| 6 | `ann-chinois`, `arith-chinois`, `mod-exactes` |
| 7, 8 | `mod-libres`, `app-classiques` (Hill) |
| 9 | `mod-projectifs` |
| 10 | `mod-noetherien`, `mod-artiniens`, `mod-fitting` |
| 11 | `mod-nakayama` |
| 12, 13 | `mod-structure`, `grp-abeliens` |
| 14 | `mod-kx` |
| 15 | `prog-alea`, `mod-kx`, `lin-reduction` |
| 16 | `codes-cycliques`, `mod-artiniens` (semi-simplicité) |
| 17 | `codes-lineaires`, `mod-structure` |
| 18 | `res-base`, `res-lwe` |

## Théorie des nombres : fiche Réciprocité quadratique

| Exercices | Nœuds |
|---|---|
| 34, 35, 36 | `arith-residus` |
| 37, 38, 39 (sommes de Gauss) | `cf-gauss` |
| 40 (preuve d'Eisenstein) | `arith-residus`, preuves 4 et 5 |
| Exposé « deux résidus consécutifs » | `arith-residus`, preuve 3 |

## Codes cycliques

Cours et exercices 3 à 13 : `codes-cycliques`, après `ann-ideaux`, `poly-quotient` et `cf-cyclique`.

## TP CrypTool et OpenSSL

| Thème | Nœuds |
|---|---|
| César, affine, Vigenère, Hill | `app-classiques` |
| Fréquences, Kasiski | `app-frequences` |
| DES, CBC, AES | `app-blocs`, `app-aes` |
| MD5, SHA, empreintes | `app-hachage` |
| RSA, OAEP, signature | `app-rsa` |
| Diffie-Hellman, ffdhe2048 | `app-dh` |
| Dérivation de clé, mots de passe | `net-motsdepasse` |

## Java, Python, réseau, Linux

| Dans le cours | Nœuds |
|---|---|
| `int`, `long`, opérateurs de bits | `prog-entiers`, `prog-bool` |
| `double` | `prog-flottants` |
| `BigInteger`, `pow(a, e, n)` | `prog-grands-entiers` |
| `hashCode`, `HashMap` | `prog-hachage` |
| `Random`, `SecureRandom` | `prog-alea` |
| Adresses, masques, VLSM | `net-adresses` |
| Trames, CRC | `net-crc` |
| OSPF, Spanning Tree | `net-graphes` |
| Charge, déni de service | `net-files` |
| `chmod`, contrôle d'accès | `net-droits` |
| IDS, SIEM | `net-detection` |
