"""
Implémentation de fonctions pour calculer la suite de Syracuse et ses métriques.
Basé sur la conjecture de Collatz.
"""

# imports
from plotly.graph_objects import Scatter, Figure

### NE PAS MODIFIER ###
def syr_plot(lsyr):
    """Affiche un graphique interactif de la suite de Syracuse.

    Args:
        lsyr (list): La suite de Syracuse à tracer.
    """
    title = "Syracuse" + " (n = " + str(lsyr[0]) + " )"
    fig = Figure({  'layout':   { 'title': {'text': title},
                                 'xaxis': {'title': {'text':"x"}},
                                 'yaxis': {'title': {'text':"y"}},
                                 }
                }
    )

    x = list(range(len(lsyr)))
    t = Scatter(x=x, y=lsyr, mode="lines+markers", marker_color = "blue")
    fig.add_trace(t)
    fig.show()


def syracuse_l(n):
    """Retourne la suite de Syracuse de source n sous forme de liste.

    Args:
        n (int): La source de la suite (u0).

    Returns:
        list: La suite de Syracuse de source n, se terminant par 1.
    """
    l = [n]
    current = n
    while current != 1:
        if current % 2 == 0:
            # Si pair, diviser par 2
            current = current // 2
        else:
            # Si impair, 3n + 1
            current = 3 * current + 1
        l.append(current)
    return l

def temps_de_vol(l):
    """Retourne le temps de vol (tv) d'une suite de Syracuse.

    Le temps de vol est le nombre d'étapes nécessaires pour atteindre 1.

    Args:
        l (list): La suite de Syracuse.

    Returns:
        int: Le temps de vol.
    """
    tv = len(l) - 1
    return tv

def temps_de_vol_en_altitude(l):
    """Retourne le temps de vol en altitude (tva) d'une suite de Syracuse.

    C'est le plus petit indice k tel que u_k+1 < u_0.

    Args:
        l (list): La suite de Syracuse.

    Returns:
        int: Le temps de vol en altitude.
    """
    u0 = l[0]
    tva = 0
    # Parcourt les termes à partir de u1 (index 1)
    for i in range(1, len(l)):
        if l[i] < u0:
            # i est l'indice de u_k+1. Le temps de vol en altitude k est donc i - 1.
            tva = i - 1
            break
    return tva


def altitude_maximale(l):
    """Retourne l'altitude maximale (am) d'une suite de Syracuse.

    C'est la valeur maximale atteinte par la suite.

    Args:
        l (list): La suite de Syracuse.

    Returns:
        int: L'altitude maximale.
    """
    am = max(l)
    return am


#### Fonction principale


def main():
    """Fonction principale pour exécuter et afficher les résultats."""

    # vos appels à la fonction secondaire ici
    lsyr = syracuse_l(15)
    # print(lsyr)
    syr_plot(lsyr)
    print("Temps de vol (tv):", temps_de_vol(lsyr))
    print("Temps de vol en altitude (tva):", temps_de_vol_en_altitude(lsyr))
    print("Altitude maximale (am):", altitude_maximale(lsyr))


if __name__ == "__main__":
    main()
