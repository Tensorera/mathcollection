# 11.3.4, Problem 3

**Label:** 11.3.4, Problem 3

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch11-s03-closed-subalgebras.tex#L163-L165)

Here is a dual criterion that removes the quantifier over subalgebras. A realizable relation has at most one infinite class, since all infinite classes force zero coefficients. For each possible common zero set $D$ take the infinite class if present, and otherwise take either the empty set or one finite class. Let $X_D$ consist of all $L^1$ functions with coefficients constant on every class and zero on $D$. Let $Y_D$ be the closed span of $e_S$ over classes other than $D$. These are closed convolution algebras inducing $r$, since the included idempotents distinguish the classes. Every closed algebra inducing $r$ with common zero set $D$ lies between $Y_D$ and $X_D$ by 11.3.2. Thus synthesis for every such algebra is equivalent to $Y_D=X_D$ for every allowed $D$.

Under the pairing $\int f\overline h\,dm$, this equality is equivalent to the following condition. Every $h\in L^\infty$ with $\sum_{n\in S}\widehat h(n)=0$ for every class outside $D$ lies in the weak-star closed span of $e_n$ for $n\in D$ and $e_n-e_m$ for $n\,r\,m$. Indeed the sum conditions describe $Y_D^\perp$, and the indicated functions define $X_D$ by their simultaneous annihilation. The double-annihilator theorem gives the claim. Relations with two infinite classes have no realizing algebra, so their universal assertion is vacuous.

This supplies a functional-analytic test but leaves a structural classification of the partitions unresolved.
