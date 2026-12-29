# GTM071 · Corrected statements

Each change below is a judgment made while solving the problem. **None was checked against the original book.** Entries marked **Look first** change the mathematics; the others repair a symbol or a missing condition.

## III.9.16 · Look first

File: `chapters/ch03-s16-9-multivalued-functions.tex`

Before:

```latex
\(r_{\chi}(1 / P_0^q) = 1\)
```

After:

```latex
\(r_{\chi}(1 / P_0^g) \geq 1\)
```

Riemann-Roch (9.12.1) with the divisor P_0^g gives 1 plus a non-negative index, so only an inequality holds (it is strict if the resulting divisor is special). The exponent must be g: the text goes on with functions that have at most g poles and with divisors of degree g.

## III.9.17 · Look first

File: `chapters/ch03-s16-9-multivalued-functions.tex`

Before:

```latex
Show that for every additive function F, dF is a (well-defined) holomorphic differential.
```

After:

```latex
Show that for every additive function F, dF is a (well-defined) meromorphic differential.
```

Additive functions are built from germs of meromorphic functions and may have poles; the next sentence speaks of their principal parts. At a pole of F the differential dF has a pole too. dF is an abelian differential of the second kind.

## III.9.17 · Look first

File: `chapters/ch03-s16-9-multivalued-functions.tex`

Before:

```latex
\tau_{P Q} = \sum_{j = 0}^{\infty} (\alpha_{j} z^{j}) d z \quad \text{ at } P,
```

After:

```latex
\tau_{P Q} = \sum_{j = 0}^{\infty} (\alpha_{j} z^{j}) d z \quad \text{ at } R,
```

The differential tau_PQ has a pole at P, so it has no power series there. The reciprocity formula relates its coefficients at R to the integral of the differential with singularity at R.

## III.7.5, Exercise

File: `chapters/ch03-s13-remarks.tex`

Before:

```latex
(of degree q in q variables)
```

After:

```latex
(of degree q in g variables)
```

The abelian differentials of the first kind form a g-dimensional space, so a polynomial in them has g variables. The degree is q, as the products are q-differentials.
