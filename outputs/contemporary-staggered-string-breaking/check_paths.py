"""Exact ordered hopping sums for an open odd chain, in units of one flux bond."""
from fractions import Fraction
from functools import lru_cache
from math import factorial


def ordered_sum(bond_costs):
    links = len(bond_costs)
    if links % 2 != 1 or min(bond_costs) <= 0:
        raise ValueError("the path needs an odd number of positive electric costs")
    bare = sum(bond_costs)
    odd_bonds = sum(1 << j for j in range(0, links, 2))
    last = (1 << links) - 1

    @lru_cache(None)
    def visit(mask):
        if mask == last:
            return 1, Fraction(1)
        paths, weight = 0, Fraction()
        for j in range(links):
            bit = 1 << j
            if mask & bit:
                continue
            if j % 2 and not (mask & (bit >> 1) and mask & (bit << 1)):
                continue
            nxt = mask | bit
            tails, contribution = visit(nxt)
            pairs = 2*(nxt & odd_bonds).bit_count() - nxt.bit_count()
            used = sum(cost for i, cost in enumerate(bond_costs) if nxt & (1 << i))
            excess = bare*pairs - used
            if nxt != last:
                assert excess > 0
                contribution /= excess
            paths += tails
            weight += contribution
        return paths, weight
    return visit(0)


def resonance_shift(links):
    """Coefficient of t squared in b_min, with K=1."""
    d = Fraction(4, 3)
    if links == 1:
        return -Fraction(7, 18)
    k = (links-1)//2
    base = (links-1)*d
    string = (k+1)*(1/(3*base) + 8/(3*(base+3)))
    string += k*(1/(links*d) + 2/(base+Fraction(10, 3)))
    screened = (3*links-2)/((links+1)*d)
    return screened - string


if __name__ == "__main__":
    for links in range(1, 16, 2):
        k = (links-1)//2
        orders, total = ordered_sum([1]*links)
        assert total == Fraction(1, (2**k*factorial(k))**2)
        print(links, orders, total, resonance_shift(links))
    for costs in ([Fraction(1, 2), 2, Fraction(1, 2)],
                  [Fraction(5, 4), Fraction(1, 2), Fraction(5, 4)],
                  [2, 1, 3, 5, 4], [4, 2, 1, 3, 7, 5, 2]):
        exact = Fraction(1)
        for j in range(1, len(costs)):
            exact /= sum(costs[j:]) if j % 2 else sum(costs[:j])
        assert ordered_sum(costs)[1] == exact
        print("bond costs", costs, "denominator weight", exact)
