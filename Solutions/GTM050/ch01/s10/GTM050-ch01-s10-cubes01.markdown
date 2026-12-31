# 1.10 — given a number which is a sum of two cubes, write it in another way as a sum of two cubes.

**Label:** given a number which is a sum of two cubes, write it in another way as a sum of two cubes.

[Source](../../../../ConvertedLatex%28EN%29/GTM050/chapters/ch01-s10-other-number-theoretic-discoveries-of-fermat.tex#L14)

**Status:** Solved

Suppose $N=a^3+b^3$ for unequal positive rationals $a,b$. The tangent to $X^3+Y^3=N$ at $(a,b)$ is parametrized by $X=a+b^2t$, $Y=b-a^2t$. Substitution gives

```math
X^3+Y^3-N=t^2\bigl(3ab(a^3+b^3)+(b^6-a^6)t\bigr).
```

Thus $t=3ab/(a^3-b^3)$ gives a second rational pair. Explicitly it is $(a(a^3+2b^3)/(a^3-b^3),-b(2a^3+b^3)/(a^3-b^3))$. One coordinate is negative, so this is distinct even up to interchange.

For a second **positive** rational pair, use the following argument. The nonsingular cubic has the rational elliptic curve model $Y^2=X^3-432N^2$ with $X=12N/(a+b)$ and $Y=36N(a-b)/(a+b)$. The inverse is $a=(36N+Y)/(6X)$ and $b=(36N-Y)/(6X)$. The point $P$ obtained has infinite order. Indeed, scale to integral $a,b$ without changing the isomorphism class over the rationals. At every prime $\ell\equiv2\pmod3$ avoiding $6N$, cubing permutes the residue field, so counting first by $Y$ gives exactly $\ell+1$ points including infinity. Reduction at a good prime is injective on torsion of order prime to that prime. By Dirichlet's theorem and the Chinese remainder theorem, for every prime $d>3$ one can choose such $\ell$ with $\ell\equiv1\pmod d$, excluding $d$ from the rational torsion order. Choosing $\ell\equiv5\pmod{12}$ and $\ell\equiv2\pmod9$ bounds its 2-part by 2 and 3-part by 3. Thus every rational torsion point has order dividing 6.

There is no rational point of order 3 when $N\ne0$. The 3-division polynomial is $3X(X^3-1728N^2)$, and $X=0$ gives a negative square while $X^3=1728N^2$ would force $N$ to be a rational cube. For positive nonzero $a,b$ this contradicts Fermat's theorem for exponent 3. Our $P$ is neither infinity nor a point of order 2 since $Y\ne0$. Hence it is nontorsion.

The real projective curve is compact. A converging subsequence of distinct multiples of $P$ gives nonzero differences approaching the identity. Adding these differences to $P$ gives infinitely many rational points approaching $P$. The inverse formulas preserve positivity in a neighborhood of $P$. Enumerating multiples until a different positive unordered pair appears therefore terminates. Clearing denominators gives positive integer equalities. If the original pair is equal, the unrestricted universal reading fails. For example $1^3+1^3=2$ has no other positive rational pair by the classical exponent-three result for three cubes in arithmetic progression, so the distinct-input qualification is essential.
