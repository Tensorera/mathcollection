# Chapter VI, §9 — Specializing Euclidean sequences

**Label:** Chapter VI, §9, verification of specialization of generic Euclidean sequences

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch06-ex08-exercise.tex#L119)

**Status:** Solved

At a fixed parameter tuple discard leading coefficients of each input until its actual specialized degree is reached. Permit a completely vanishing input to become the zero polynomial. Record each discarded coefficient as an equality to zero and each retained leading coefficient as a nonvanishing condition. If the divisor specializes to zero, stop. Otherwise the pseudo-division identity specializes with nonzero leading-coefficient multiplier, and its remainder still has degree below the specialized divisor. Discard its vanishing leading terms in the same manner and continue.

After a possible initial step with smaller dividend, nonzero remainder degrees strictly decrease. This gives a finite branch satisfying all its recorded conditions. Conversely the conditions force precisely the indicated specialized degrees and identities. Over the specialized field the nonzero multipliers are units, so the common divisors of each successive pair are unchanged. The last nonzero term is consequently a greatest common divisor up to a unit. Both-zero inputs are treated separately with gcd zero. Pseudo-division of each original input by that last term has specialized remainder zero by divisibility, yielding the indicated cofactor identities. Finite branching and bounded degree descent give the asserted rational cover.
