# GTM064 · Chapter 2 · 2.2.4. (linearity of equivalence classes)

- **Label:** 2.2.4. (linearity of equivalence classes)
- **Statement:** [§2.2.4, line 303](../../../../ConvertedLatex%28EN%29/GTM064/chapters/ch02-s02-translates-of-functions-characters-and-exponentials-the-invariant-integral.tex#L303)
- **Status:** Solved

Define $a[f]+b[g]=[af+bg]$. Replacing either representative changes the combination only on the union of two null sets, so this is well defined. For $0<p<\infty$ use

```math
|af+bg|^p\le\max(1,2^{p-1})(|a|^p|f|^p+|b|^p|g|^p).
```

For $p\le1$ this follows from subadditivity of $t^p$ on nonnegative numbers, and for $p\ge1$ from convexity. Integration proves closure. For $p=\infty$ the essential bound is at most $|a|\|f\|_\infty+|b|\|g\|_\infty$. All vector space identities descend from the pointwise identities, with zero class $[0]$ and inverse $[-f]$. Linearity of the $C^k$ spaces follows directly from linearity of differentiation.
