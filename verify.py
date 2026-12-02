#!/usr/bin/env python3
"""Independently evaluate binomial coefficients for the A383505 note."""

from array import array
from fractions import Fraction
from math import comb, isqrt


def check(condition, record):
    if not condition:
        raise AssertionError(record)


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


class PrimePowerBinomial:
    """Binomial coefficients modulo p**e using factorial unit parts."""

    def __init__(self, p, e):
        self.p = p
        self.e = e
        self.modulus = p**e
        compact_prefix = array("I", [1])
        capacity = 1 << (8 * compact_prefix.itemsize)
        self.prefix = compact_prefix if self.modulus <= capacity else [1]
        for u in range(1, self.modulus):
            factor = u if u % p else 1
            self.prefix.append(self.prefix[-1] * factor % self.modulus)

    def factorial_parts(self, n):
        """Return v_p(n!) and (n! / p**v_p(n!)) modulo p**e."""
        valuation, unit = 0, 1
        while n:
            blocks, tail = divmod(n, self.modulus)
            unit *= pow(self.prefix[-1], blocks, self.modulus) * self.prefix[tail]
            unit %= self.modulus
            n //= self.p
            valuation += n
        return valuation, unit

    def choose(self, n, k):
        if k > n:
            return 0
        v_n, u_n = self.factorial_parts(n)
        v_k, u_k = self.factorial_parts(k)
        v_rest, u_rest = self.factorial_parts(n - k)
        valuation = v_n - v_k - v_rest
        if valuation >= self.e:
            return 0
        return u_n * self.p**valuation * pow(u_k * u_rest, -1, self.modulus) % self.modulus


def check_small_coefficients():
    cases = 0
    for p in (2, 3, 5, 7):
        for e in range(1, 5):
            formula = PrimePowerBinomial(p, e)
            for n in range(121):
                for k in range(n + 2):
                    expected = comb(n, k) % formula.modulus
                    check(formula.choose(n, k) == expected, (p, e, n, k, expected))
                    cases += 1
    print(f"Exact binomial cross-check: {cases:,} coefficients.")


def check_prime_powers():
    criteria = witnesses = 0
    for p in range(2, 101):
        if not is_prime(p):
            continue
        e = 1
        while (n := p**e) <= 50_000:
            formula = PrimePowerBinomial(p, e)
            actual = formula.choose(n * (n - 1), n)
            if n <= 300:
                check(actual == comb(n * (n - 1), n) % n, (n, actual))
            if p in (2, 3):
                expected_minimum = e <= 2
            else:
                reduced_power = p**((e - 1) // 3)
                central = comb(2 * reduced_power - 1, reduced_power - 1)
                expected_minimum = central % n == 1
            check((actual == n - 1) == expected_minimum, (p, e, actual))
            criteria += 1
            if p != 2:
                d = 2 if p == 3 else 3
                k = p**(e + max(0, e - d)) - 1
                check(formula.choose(n * k, k + 1) == n - 1, (p, e, k))
                witnesses += 1
            e += 1
    print(f"First-candidate criteria: {criteria}. Odd prime-power witnesses: {witnesses}.")


def check_scaling_ratios():
    cases = 0
    for p in (3, 5, 7, 11, 13, 17, 19, 23, 31, 43):
        delta = comb(2 * p - 1, p - 1) - 1
        for a in range(2, 37):
            for b in range(1, a):
                product = a * b * (a - b)
                ratio = Fraction(comb(p * a, p * b), comb(a, b))
                error = ratio - (1 + Fraction(product, 2) * delta)
                exponent = 5 if p >= 7 or (p == 5 and product % 5 == 0) else 4
                check(error.denominator % p != 0 and error.numerator % p**exponent == 0,
                      (p, a, b, exponent, error))
                cases += 1
    print(f"Scaling-ratio checks: {cases:,} exact fractions.")


def check_sixth_power_ratios():
    cases = 0
    for p in (5, 7, 11, 13, 17, 19, 23, 31):
        delta = comb(2 * p - 1, p - 1) - 1
        h4 = sum(Fraction(1, s**4) for s in range(1, p))
        for a in range(2, 37):
            for b in range(1, a):
                product = a * b * (a - b)
                ratio = Fraction(comb(p * a, p * b), comb(a, b))
                expected = (1 + Fraction(product * delta, 2)
                            - Fraction(p**4 * product * (a*a - a*b + b*b - 3), 4) * h4)
                error = ratio - expected
                check(error.denominator % p != 0 and error.numerator % p**6 == 0,
                      (p, a, b, error))
                cases += 1
    print(f"Sixth-power scaling ratios: {cases:,} exact fractions.")


def check_sixth_power_minima():
    total = 0
    for p, expected_first in ((5, 125), (7, 343), (11, 483), (13, 909)):
        modulus = p * p
        delta = comb(2 * p - 1, p - 1) - 1
        check(delta % p**3 == 0 and delta % p**4 != 0, (p, delta))
        h4 = sum(pow(s**4, -1, p) for s in range(1, p)) % p
        gamma = (delta // p**3 + p * h4) % modulus
        inverse_gamma = pow(gamma, -1, p)
        harmonic = [0]
        for s in range(1, p):
            harmonic.append((harmonic[-1] + pow(s, -1, modulus)) % modulus)
        predicted = {p**3}
        for v, h_v in enumerate(harmonic):
            j = (2 * h_v * inverse_gamma - 1) % p
            ell = v * p + j + 1
            if ell % 2 == 0 and (ell * gamma - 2 * h_v - 2 * p * harmonic[j]) % modulus == 0:
                predicted.add(p * ell - 1)
        check(min(predicted) == expected_first, (p, predicted, expected_first))
        formula = PrimePowerBinomial(p, 6)
        n = formula.modulus
        for c in range(1, p**3 + 1):
            residue = formula.choose(n * (n*c - 1), n*c)
            check((residue == n - 1) == (c in predicted), (p, c, residue))
            total += 1
        print(f"p = {p}: sixth-power minimum at c = {expected_first:,}, a(p^6) = {n*expected_first-1:,}.")
    print(f"Sixth-power minima: {total:,} admissible candidates checked.")


def check_seventh_power_ratios():
    cases = 0
    for p in (5, 7, 11, 13, 17, 19, 23, 31):
        delta = comb(2*p-1, p-1) - 1
        h4 = sum(Fraction(1, s**4) for s in range(1, p))
        for a in range(2, 31):
            for b in range(1, a):
                product = a*b*(a-b)
                if p in (5, 7) and product % p:
                    continue
                weight = product // 2
                ratio = Fraction(comb(p*a, p*b), comb(a, b))
                expected = (1 + weight*delta
                            - Fraction(p**4 * product * (a*a-a*b+b*b-3), 4)*h4)
                if p >= 11:
                    expected += comb(weight, 2)*delta**2
                error = ratio - expected
                check(error.denominator % p != 0 and error.numerator % p**7 == 0,
                      (p, a, b, error))
                cases += 1
    print(f"Seventh-power scaling ratios: {cases:,} exact fractions.")


def check_seventh_power_minima():
    total = 0
    for p, expected in ((5, 625), (7, 195), (11, 8777)):
        modulus = p**3
        delta = comb(2*p-1, p-1) - 1
        check(delta % p**3 == 0 and delta % p**4 != 0, (p, delta))
        h4 = sum(pow(s**4, -1, modulus) for s in range(1, p)) % modulus
        gamma = (delta//p**3 + p*h4) % modulus
        inverse_two = pow(2, -1, modulus)
        h1, h2 = [0], [0]
        for i in range(1, p):
            inverse = pow(i, -1, modulus)
            h1.append((h1[-1] + inverse) % modulus)
            h2.append((h2[-1] + inverse**2) % modulus)
        passing = {p**4}
        for ell in range(2, p**3, 2):
            a, remainder = divmod(ell-1, p**2)
            b, d = divmod(remainder, p)
            left = ell*gamma + p**2*inverse_two*ell**2*h4
            right = 2*(h1[a] + p*h1[b] - p**2*a*h2[b] + p**2*h1[d])
            if (left - right) % modulus == 0:
                passing.add(p*ell-1)
        check(min(passing) == expected, (p, passing, expected))
        formula = PrimePowerBinomial(p, 7)
        n = formula.modulus
        for c in range(1, p**4+1):
            residue = formula.choose(n*(n*c-1), n*c)
            check((residue == n-1) == (c in passing), (p, c, residue))
            total += 1
        print(f"p = {p}: seventh-power minimum at c = {expected:,}, a(p^7) = {n*expected-1:,}.")
    print(f"Seventh-power minima: {total:,} admissible candidates checked.")


def check_minimum(p, exponent, expected):
    formula = PrimePowerBinomial(p, exponent)
    n = formula.modulus
    for c in range(1, expected + 1):
        k = n * c - 1
        works = formula.choose(n * k, k + 1) == n - 1
        check(works == (c == expected), (p, exponent, c, expected))


def check_exact_minima():
    check_minimum(3, 3, 3)
    for p in (5, 7, 11, 13, 17, 19):
        delta = comb(2 * p - 1, p - 1) - 1
        gamma, remainder = divmod(delta, p**3)
        check(remainder == 0 and gamma % p != 0, (p, delta))
        check_minimum(p, 4, p)
        harmonic = 0
        first = p * p
        for j in range(1, p - 1):
            harmonic = (harmonic + pow(j, -1, p)) % p
            ell = j + 1
            if ell % 2 == 0 and (2 * harmonic - ell * gamma) % p == 0:
                first = ell * p - 1
                break
        check_minimum(p, 5, first)
    print("Exact minimum checks: 13 moduli, exhausting every earlier admissible candidate.")


def check_wolstenholme_examples():
    records = (
        (16843, 168483852, 83574966, None),
        (2124679, 1404255092449, 4965374823, 4366807161790),
    )
    for p, expected_quotient, expected_h4, expected_ell in records:
        check(is_prime(p), (p, "primality"))
        modulus = p**6
        p2 = p*p
        central = 1
        h4 = 0
        harmonic = array("Q", [0])
        for u in range(1, p):
            inverse = pow(u, -1, modulus)
            central = central * (1 + p*inverse) % modulus
            h4 = (h4 + pow(inverse, 4, p2)) % p2
            harmonic.append((harmonic[-1] + inverse) % p2)
        quotient, remainder = divmod(central - 1, p**4)
        check(remainder == 0 and quotient == expected_quotient and quotient % p != 0,
              (p, quotient, remainder))
        check(h4 == expected_h4 and h4 % p == 0, (p, h4))
        print(f"p = {p:,}: (C_1 - 1) / p^4 is congruent to {quotient % p:,} modulo p.")
        for j in range(1, p-1, 2):
            ell = j + 1
            check((2*harmonic[j] - ell*quotient) % p != 0, (p, ell))
        print(f"p = {p:,}: sixth-power rule gives c = p^2, so a(p^6) = p^8 - 1.")

        gamma = (quotient + h4) % p2
        inverse_gamma = pow(gamma, -1, p)
        first = None
        for v, h_v in enumerate(harmonic):
            j = (2*h_v*inverse_gamma - 1) % p
            ell = v*p + j + 1
            if ell % 2 == 0 and (ell*gamma - 2*h_v - 2*p*harmonic[j]) % p2 == 0:
                first = ell
                break
        check(first == expected_ell, (p, first, expected_ell))
        c = p**3 if first is None else p*first - 1
        print(f"p = {p:,}: seventh-power rule gives c = {c:,}.")


def check_binary_minima():
    checked_earlier = 0
    for r in range(1, 11):
        q = 2**r
        n = q**2
        expected = q - 1
        formula = PrimePowerBinomial(2, 2 * r)
        for c in range(1, expected + 1):
            k = n * c - 1
            check((formula.choose(n * k, k + 1) == n - 1) == (c == expected),
                  (n, c, expected))
        checked_earlier += expected - 1
        if r <= 4:
            k = n * expected - 1
            check(comb(n * k, k + 1) % n == n - 1, (n, k, "exact"))
    print(f"Even powers of two: 10 minima, {checked_earlier:,} earlier candidates excluded.")

    for exponent, expected in ((3, 10), (5, 42), (7, 41), (9, 578), (11, 3150), (13, 3445)):
        check_minimum(2, exponent, expected)
    print("Odd powers of two: checked exact minima at exponents 3, 5, 7, 9, 11, and 13.")


if __name__ == "__main__":
    check_small_coefficients()
    check_prime_powers()
    check_binary_minima()
    check_scaling_ratios()
    check_exact_minima()
    check_sixth_power_ratios()
    check_sixth_power_minima()
    check_seventh_power_ratios()
    check_seventh_power_minima()
    check_wolstenholme_examples()
    print("All checks passed.")
