"""Check the two 2026 RSA factoring records yourself, with nothing but Python's standard library.

    python3 verify_records.py

Finding these factors took GPU-years. Checking them takes microseconds. That asymmetry is
what RSA's security rests on.
"""
import random
import time

RECORDS = {
    # Cognition (Eric Lu + Devin), 2026-09-03. https://cognition.com/blog/factoring-rsa-260
    "RSA-260": (
        22112825529529666435281085255026230927612089502470015394413748319128822941402001986512729726569746599085900330031400051170742204560859276357953757185954298838958709229238491006703034124620545784566413664540684214361293017694020846391065875914794251435144458199,
        4397328654844826923795068102505872571721883526553349659561256924505973939597593482272505698004801207988043088656411102133523080581,
        5028695206842569864686141618253083416610081090075366674776775706538324961364412200138116378509733307971876652984898985905923678379,
    ),
    # Stephen Weis + Claude, 2026-09-19. https://saweis.net/posts/rsa-896.html
    "RSA-896": (
        int("4120234369866595438555313653325759481798116998443279828454556264"
            "3387644556524842619809887042316184187926142024718886949256093177"
            "6375033421130982397485150944909106910269861031862704114880866970"
            "5649029036536588674337317208131041051908642547932826013912576240"
            "33946373269391"),
        int("636606729769440499166579950236036751749912014371509557713570027"
            "508971809534551913252252094954941974952859310861988904737359709"
            "200557919"),
        int("647218161102195448058768698177623951380616936266986989243011933"
            "572862870905830904361851542450154852431416136790787107595965374"
            "752513489"),
    ),
}

# Weis's published GNFS polynomial pair: f of degree 6, g = Y1*x + Y0.
WEIS_POLY = {
    "Y0": -13251813291383946856267859335343621268178701,
    "Y1": 73476233331852469840135261,
    "c": [47116807724228742541747038893184760096436784698070199672,
          -32945633819741939141253692412171597093977742630162,
          -2025961670739321318539049635089452233067707,
          195344412542670829135241100477177798,
          4560157188630514979797057951,
          -203811845861588319720,
          -608639391360],
}


def probably_prime(n, rounds=40):
    """Miller-Rabin. A composite survives each round with probability at most 1/4."""
    if n < 4:
        return n in (2, 3)
    d, s = n - 1, 0
    while d % 2 == 0:
        d, s = d // 2, s + 1
    for _ in range(rounds):
        x = pow(random.randrange(2, n - 1), d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


for name, (n, p, q) in RECORDS.items():
    t = time.perf_counter()
    ok = p * q == n
    us = (time.perf_counter() - t) * 1e6
    print(f"{name}: {n.bit_length()} bits, {len(str(n))} digits | p*q == N: {ok} ({us:.1f} us) "
          f"| p, q prime: {probably_prime(p) and probably_prime(q)}")

n = RECORDS["RSA-896"][0]
c, Y0, Y1 = WEIS_POLY["c"], WEIS_POLY["Y0"], WEIS_POLY["Y1"]
res = sum(ci * (-Y0) ** i * Y1 ** (6 - i) for i, ci in enumerate(c))
print(f"RSA-896 polynomial pair: Res(f, g) = {res // n} * N (exact: {res % n == 0})")
