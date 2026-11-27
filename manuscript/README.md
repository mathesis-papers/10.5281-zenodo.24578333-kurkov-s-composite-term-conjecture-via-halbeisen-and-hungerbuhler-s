# Kurkov's composite-term conjecture

Build `note.tex` with Tectonic 0.17.0 (`tectonic note.tex`) or run `pdflatex note.tex` twice. The bibliography is included in `note.tex`.

Run `python3 verify.py` with Python 3.9 or later. This compares exact polynomial coefficient gcds for $1\le n\le80$, compares shifted coefficient gcds for $1\le n\le40$ and $-8\le r\le8$, and checks agreement between the unshifted factorial-sum residue and prime-divisor criteria for $1\le n\le5579$. To also compare all 2,000 terms in the [OEIS A248667 table](https://oeis.org/A248667/b248667.txt), save the table as `b248667.txt` and run `python3 verify.py --oeis-table b248667.txt`.

The [pinned Lean file](https://raw.githubusercontent.com/the-omega-institute/trureturing/40ae81c09797bef5d9be159508ca5f85dae9f958/D5/S3/Arith/PolynomialValues/KurkovA248667CompositeFactorization.lean) contains `result`, which proves existence of the increasing enumeration and the composite-term factorization stated by Kurkov. The lemmas `source_prime_support` and `source_divisor_closed` give the unshifted prime-divisor criterion and closure under positive divisors. The shifted criterion, related OEIS identities, and unique factorization into prime terms have written proofs. The Python calculations check finite ranges; the proofs apply to all positive indices.

The note is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
