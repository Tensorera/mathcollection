# Chapter I, §15 — Cyclic factor set conditions (69)

**Label:** Chapter I, §15, verification of the cyclic factor set conditions (69)

[Source](../../../../ConvertedLatex%28EN%29/GTM032/chapters/ch15-galois-cohomology.tex#L145)

**Status:** Solved

For $0\le i,j<n$ put $c(i,j)=\lfloor(i+j)/n\rfloor$ and write $[a]$ for the least nonnegative residue modulo $n$. Then $\mu_{g^i,g^j}=\alpha^{c(i,j)}$. Since $\alpha\in\Phi^*$ is fixed by the group, the exponent of the left side of (69) is

```math
c(i,j)+c([i+j],k)=\left\lfloor\frac{i+j+k}{n}\right\rfloor.
```

The exponent of the right side is $c(i,[j+k])+c(j,k)$, which equals the same integer on substituting $[j+k]=j+k-nc(j,k)$. This proves the factor set condition for every triple, including sums equal to $n$ or $2n$.
