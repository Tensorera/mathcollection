# 11.3.4, Problem 3

**Label:** 11.3.4, Problem 3

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch11-s03-closed-subalgebras.tex#L163-L165)

Here is a dual criterion that removes the quantifier over subalgebras. A realizable relation has at most one infinite class, since all infinite classes force zero coefficients. For each possible common zero set $D$ take the infinite class if present, and otherwise take either the empty set or one finite class. Let $X_D$ consist of all $L^1$ functions with coefficients constant on every class and zero on $D$. Let $Y_D$ be the closed span of $e_S$ over classes other than $D$. These are closed convolution algebras inducing $r$, since the included idempotents distinguish the classes. Every closed algebra inducing $r$ with common zero set $D$ lies between $Y_D$ and $X_D$ by 11.3.2. Thus synthesis for every such algebra is equivalent to $Y_D=X_D$ for every allowed $D$.

Under the pairing $\int f\overline h\,dm$, this equality is equivalent to the following condition. Every $h\in L^\infty$ with $\sum_{n\in S}\widehat h(n)=0$ for every class outside $D$ lies in the weak-star closed span of $e_n$ for $n\in D$ and $e_n-e_m$ for $n\,r\,m$. Indeed the sum conditions describe $Y_D^\perp$, and the indicated functions define $X_D$ by their simultaneous annihilation. The double-annihilator theorem gives the claim. Relations with two infinite classes have no realizing algebra, so their universal assertion is vacuous.


One can also give an exact classification using only integer partitions and finite numerical tests. It is a well-foundedness criterion, potentially infinite to check. For at most one infinite class, it suffices to use $D$ equal to that class if present and empty otherwise. Indeed when all classes are finite, equality for the empty choice implies equality for any omitted class $S$ by applying the continuous projection $f\mapsto f-\widehat f(S)e_S$ on $X_\varnothing$ to approximants.

Order the finite classes by first appearance in $0,1,-1,2,-2,\ldots$. At level $j\ge1$ list all polynomials $q$ formed from the first $j$ class sums (or all if fewer), with complex rational coefficients whose real and imaginary parts have absolute numerator and positive denominator at most $j$. Call this finite list $F_j$.

Use the following numerical rule for any rational trigonometric polynomial $P=\sum c_n e_n$. Put $H=\sum |n|(|\Re c_n|+|\Im c_n|)$ and let $A_j(P)$ be the average of $|P|$ on the equally spaced roots of unity of order $1+\lceil 8\cdot 2^j H\rceil$. These are real algebraic numbers. By the derivative bound $H$,
$|A_j(P)-\|P\|_1|\le 2^{-j}$.

**Partition test.** Include every relation with multiple infinite classes. For the others include exactly those for which the following tree has no infinite branch. Its nodes are finite sequences of arbitrary complex rational trigonometric polynomials $P_1,\ldots,P_k$ satisfying at every available index $j$:

- $A_j(P_{j+1}-P_j)\le 3\cdot 2^{-j}$ when $j<k$.
- On $[-j,j]$ coefficients at related indices differ by at most $2^{-j}$ in modulus, and coefficients on $D$ there have modulus at most $2^{-j}$, all for $P_j$.
- $A_j(P_j-q)\ge 2$ for every $q\in F_j$.

Each node uses finite data from the partition (including the full finite classes listed). A branch gives an $L^1$ Cauchy sequence by the first test. Its limit belongs to $X_D$ by the second and has distance at least two from every member of $\bigcup_j F_j$ by the third. This union is dense in $Y_D$, so synthesis fails. Conversely if equality fails, scale an element of $X_D$ to distance four from $Y_D$ and approximate it in $L^1$ within $2^{-j-2}$ by rational polynomials $P_j$ using Fejér means and coefficient rounding. The triangle inequality, the norm-one coefficient functionals and the sampling error give all three tests. This proves necessity and sufficiency without quantifying over algebras or function spaces in the test itself.
