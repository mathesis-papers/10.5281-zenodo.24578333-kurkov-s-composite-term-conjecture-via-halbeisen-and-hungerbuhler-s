"""Check the finite domains stated in the note with integer arithmetic."""

from argparse import ArgumentParser
from math import gcd, isqrt
from pathlib import Path


def factorial_sum_mod(index, modulus):
    value = 1
    for multiplier in range(1, index + 1):
        value = (multiplier * value + 1) % modulus
    return value % modulus


def numerator_coefficients(index, shift=0):
    coefficients = [0] * index
    tail = [1]
    for start in range(index - 1, -1, -1):
        for degree, coefficient in enumerate(tail):
            coefficients[degree] += coefficient
        if start:
            product = [0] * (len(tail) + 1)
            for degree, coefficient in enumerate(tail):
                product[degree] += (start + shift) * coefficient
                product[degree + 1] += index * coefficient
            tail = product
    return coefficients


def primes_through(bound):
    return [candidate for candidate in range(2, bound + 1)
            if all(candidate % divisor for divisor in range(2, isqrt(candidate) + 1))]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--oeis-table', type=Path)
    table_path = parser.parse_args().oeis_table
    bound = 5579
    excluded = [prime for prime in primes_through(bound)
                if factorial_sum_mod(prime - 1, prime) == 0]
    terms = []
    for index in range(1, bound + 1):
        prime_test = all(index % prime != 0 for prime in excluded)
        modular_test = gcd(index, factorial_sum_mod(index - 1, index)) == 1
        if prime_test != modular_test:
            raise ValueError(f'Prime-divisor and modular tests disagree at {index}')
        if index <= 80:
            coefficients = numerator_coefficients(index)
            if coefficients[-1] != index ** (index - 1):
                raise ValueError(f'Incorrect leading coefficient at {index}')
            if (gcd(*coefficients) == 1) != prime_test:
                raise ValueError(f'Coefficient gcd and prime-divisor test disagree at {index}')
        if prime_test:
            terms.append(index)
    print('Exact coefficient check: agreement for n = 1 through 80.')
    for index in range(1, 41):
        for shift in range(-8, 9):
            expected = all(factorial_sum_mod((shift - 1) % prime, prime)
                           for prime in primes_through(index) if index % prime == 0)
            actual = gcd(*numerator_coefficients(index, shift)) == 1
            if actual != expected:
                raise ValueError(f'Shifted criterion disagrees at n={index}, r={shift}')
    print('Shifted criterion: agreement for n = 1 through 40 and r = -8 through 8.')
    print(f'Modular and prime-divisor tests: agreement for n = 1 through {bound}.')
    print(f'Excluded primes through {bound}: {", ".join(map(str, excluded))}.')
    if table_path:
        rows = [tuple(map(int, line.split())) for line in table_path.read_text().splitlines()
                if line.strip() and not line.lstrip().startswith('#')]
        if len(rows) != 2000 or rows != list(enumerate(terms, start=1)):
            raise ValueError('The table disagrees with the computed sequence through 5579')
        print('OEIS A248667: agreement at positions 1 through 2000.')


if __name__ == '__main__':
    main()
