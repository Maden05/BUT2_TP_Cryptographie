import math

def vernam(message, cle):
    """
    Fonction implémentant le chiffre de Vernam.
    """
    message = str(message)
    cle = str(cle)
    result = ""

    for i in range(len(message)):
        result += str(int(bool(int(message[i])) ^ bool(int(cle[i % len(cle)]))))

    return result

#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def PGCD(nombre1, nombre2):
    """
    Fonction renvoyant le plus grand diviseur commun entre deux nombres
    à l'aide de l'algorithme d'Euclide.
    """
    reste = nombre1 % nombre2
    if reste == 0:
        return nombre2
    return PGCD(nombre2, reste)

#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def crible_eratosthene(N):
    """
    Fonction implémentant le crible d'Érastothène,
    un algorithme permettant de trouver tous les nombres premiers inférieurs à N,
    passé en paramètre.
    """
    premiers = []
    L = [True] * N
    L[1] = False
    for i in range(2,N):
        if L[i]:
            for j in range(i*i, N, i):
                L[j] = False
    for i in range(2,N):
        if L[i]:
            premiers.append(i)
    return premiers

#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def decomposition_primaire(N):
    """
    Fonction renvoyant une liste contenant tous les nombres premiers
    dont le produit est égal au paramètre.
    """
    if N <= 1:
        return []
    nombres_premiers = crible_eratosthene(int(math.isqrt(N)) + 1)
    decomposition = []
    for p in nombres_premiers:
        while N % p == 0:
            decomposition.append(p)
            N //= p
    if N > 1:
        decomposition.append(N)
    return decomposition


def indicateur_euler(N):
    # Trouver les facteurs premiers uniques
    facteurs_premiers = set(decomposition_primaire(N))
    # Appliquer la formule de la fonction indicatrice d'Euler
    phi = N
    for p in facteurs_premiers:
        phi *= (1 - 1 / p)
    return int(phi)

#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#Coef de BEZOU
def euclide_etendu(a, b):
    #code sur wikipedia en naturel
    r, u, v, r_bis, u_bis, v_bis = a, 1, 0, b, 0, 1
    while r_bis != 0:
        q = r//r_bis
        r, u, v, r_bis, u_bis, v_bis = r_bis, u_bis, v_bis, r - q * r_bis, u - q * u_bis, v - q * v_bis
    return r, u, v

#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
#Il faut mettre deux nombre qui sont premiers entre eux
def inverse_modulaire(a, n):
    """
    Fonction pour trouver l'inverse modulaire de a modulo n
    en utilisant l'algorithme d'Euclide étendu.
    """
    pgcd, x, y = euclide_etendu(a, n)
    if pgcd != 1:
        raise ValueError(f"{a} et {n} ne sont pas premiers entre eux, donc l'inverse modulaire n'existe pas.")
    return x % n

#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

def exponentiation_modulaire(base, exp, mod):
    """
    Fonction pour calculer (base^exp) % mod en utilisant l'exponentiation rapide.
    """
    result = 1
    base = base % mod
    while exp > 0:
        if exp % 2 == 1:  # Si exp est impair
            result = (result * base) % mod
        exp = exp >> 1  # Diviser exp par 2
        base = (base * base) % mod
    return result

#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

def RSA(n, p, e, M, decodage):
    #n et p doivent etre premier
    #e premier avec N(N =n*p)
    if not (n > 1 and p > 1):
    #if not all(map(lambda x: x > 1 and isinstance(x, int), [n, p])):
        raise ValueError("n et p doivent être des nombres premiers.")
    N = n * p
    if M >= N:
        raise ValueError(f"Le message M={M} doit être strictement inférieur à N={N}.")
    phi = (n - 1) * (p - 1)
    if decodage:
        d = inverse_modulaire(e, phi)
        return exponentiation_modulaire(M, d, N)
    else:
        return exponentiation_modulaire(M, e, N)

#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# n, p, e = 61, 53, 17  # Clé publique
# M = 42  # Message à chiffrer
# chiffre = RSA(n, p, e, M, False)
# dechiffre = RSA(n, p, e, chiffre, True)
#
# print(f"Message original : {M}")
# print(f"Message chiffré : {chiffre}")
# print(f"Message déchiffré : {dechiffre}")

#print(euclide_etendu(23,91))
print(indicateur_euler(200))
#print(inverse_modulaire(23,91))
#print(exponentiation_modulaire(5,45,17))
