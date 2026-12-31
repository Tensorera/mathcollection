# GTM036 · 6L

- **Statement:** [ch02-ex03-problems.tex · 6L](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch02-ex03-problems.tex)
- **Status:** Solved

(a,b) Use $q(f)=\int\min(1,\vert f\vert)\,d\mu$. Truncation is subadditive and scalar contractions decrease it. Dominated convergence with integrable bound one gives 6C(iv), hence pseudometrizability. For $0<r\le1$,
```math
r\mu(\vert f\vert>r)\le q(f)\le r\mu(X)+\mu(\vert f\vert>r).
```
Thus $q<1/n^2$ implies membership in $U_n$, and there $q\le(\mu(X)+1)/n$. This proves the base assertion and both convergence implications by taking small $r$ first.

(c) Partition into $m>n$ equal measurable pieces. Every function is the average of its restrictions extended by zero and multiplied by $m$, each in $U_n$. A continuous functional bounded by one on some $U_n$ is therefore bounded globally and zero.

The positivity assertion fails for actual functions since point evaluation is positive. For classes modulo null sets suppose a positive functional takes value one on $g\ge0$ (normalize the absolute value of a witness). Starting with the interval, choose successive dyadic halves retaining at least half the preceding value on restricted $g$. On the resulting nested $I_n$ the values are at least $2^{-n}$. The sum $\sum 2^n g1_{I_n}$ is finite off their null intersection, where it may be reset to zero. Its functional value dominates every partial sum value, at least the number of terms, impossible.
