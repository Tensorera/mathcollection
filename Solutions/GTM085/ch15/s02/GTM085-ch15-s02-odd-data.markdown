# 15.2.2 (odd sign data)

**Label:** 15.2.2 (odd sign data)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s02-construction-and-examples-of-sidon-sets.tex#L25-L35) · [Conclusion](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s02-construction-and-examples-of-sidon-sets.tex#L126-L141)

For odd real data $\phi$ of magnitude $b$ on the symmetric set with zero omitted, replace each even factor by

```math
1-i\phi(n_k)e^{in_kx}-i\phi(-n_k)e^{-in_kx}=1+2\phi(n_k)\sin(n_kx).
```

This is at least $1-2b>0$. Its two nonconstant coefficients have magnitude $b$ and values $-i\phi(\pm n_k)$. Thus the same support counting and geometric sum give error at most $b/(2t)$ per piece. The positive limiting measures sum to a measure $\nu$ satisfying $|\widehat\nu(n)+i\phi(n)|\leq b/2$ on $E$. Multiplication by $i/b$ produces a complex measure approximating $\phi/b$ to error at most $1/2$. The factor $i$ restores the prescribed real odd data. Together with the even construction this meets 15.1.6 and proves the Sidon assertion.
