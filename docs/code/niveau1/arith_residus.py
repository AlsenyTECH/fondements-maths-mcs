def legendre(a, p):
    "Symbole de Legendre (a/p), p premier impair, par le critère d'Euler."
    r = pow(a, (p - 1) // 2, p)
    return -1 if r == p - 1 else r


def jacobi(a, n):
    "Symbole de Jacobi (a/n), n impair > 0, sans factoriser n."
    if n <= 0 or n % 2 == 0:
        raise ValueError("n doit être impair et positif")
    a, signe = a % n, 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):              # complément : (2/n)
                signe = -signe
        a, n = n, a                          # réciprocité : on renverse
        if a % 4 == 3 and n % 4 == 3:
            signe = -signe
        a %= n
    return signe if n == 1 else 0


def paires(p):
    "Nombre de x dans {1, ..., p-2} tels que x et x+1 soient des carrés modulo p."
    return sum(legendre(x, p) == 1 and legendre(x + 1, p) == 1 for x in range(1, p - 1))


if __name__ == "__main__":
    print("(30/53) =", legendre(30, 53), "et", jacobi(30, 53))
    print("(1001/9907) =", jacobi(1001, 9907))
    for p in (5, 7, 11, 13, 101):
        print("p = %3d : %2d paires, formule %2d" % (p, paires(p), (p - 4 - legendre(-1, p)) // 4))
