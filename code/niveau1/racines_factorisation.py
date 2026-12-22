from math import gcd

p, q = 10007, 10009
n = p * q

x = 123456
a = x * x % n                       # on ne donne à l'algorithme que a

# Une racine y avec y = x (mod p) et y = -x (mod q), par le théorème chinois
y = (x * q * pow(q, -1, p) - x * p * pow(p, -1, q)) % n

print("y est une racine de a :", y * y % n == a)
print("y différent de x et -x :", y not in (x, n - x))
print("facteurs trouvés :", gcd(y - x, n), gcd(y + x, n))
