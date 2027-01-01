# 11.3.1. Examples. (IV). (4)

**Label:** 11.3.1. Examples. (IV). (4)

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch04-s11-ss03-examples-of-sylow-p-subgroups.tex#L60)

**Status:** Solved

Any nonzero first row in $\mathbf F_q^n$ can be extended to a basis and hence to a nonsingular matrix. Once $i$ independent rows are chosen, their span has $q^i$ vectors. The next row can be any of the $q^n-q^i$ vectors outside that span, each again extendible to a basis. Counting ordered bases gives

```math
|\mathbf{GL}_n(q)|=\prod_{i=0}^{n-1}(q^n-q^i)=q^{n(n-1)/2}\prod_{j=1}^n(q^j-1).
```

Since $q=p^m$, every $q^j-1$ is prime to $p$. The unitriangular subgroup has exactly $n(n-1)/2$ independently chosen entries above the diagonal and therefore order $q^{n(n-1)/2}$. This is the entire $p$-part of the general linear group order, proving it is Sylow. For $n=1$ that subgroup is trivial, in agreement with the formula.
