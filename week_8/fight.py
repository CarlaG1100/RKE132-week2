import random


def calculate_hit(name, weapon):
    '''
    Arvutab loogijou vastavalt kangelase nime pikkusele ja relva nime pikkusele.

    Loogijoud = kangelase nime pikkus + juhuslik arv vahemikus 0 kuni relva pikkus.

    Args:
    hero_name (str): Tegelase nimi.
    weapon (str): Relva nimi.

    Returns:
    Int: Loogijou arvuline vaartus.


'''



    baas = len(name)
    boonus = random.randint(0, len(weapon))

    return baas + boonus