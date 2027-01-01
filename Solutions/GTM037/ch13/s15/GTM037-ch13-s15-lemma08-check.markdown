# Lemma 13.8. — Integer quantifier elimination

**Label:** Lemma 13.8.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch13-s15-the-theory-of-z-z.tex#L36) · [Final bounded interval test](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch13-s15-the-theory-of-z-z.tex#L156)

**Status:** Solved

Every term is an effectively computed integer linear expression. Treat equality, strict inequality and congruence as basic predicates. Boolean steps preserve the desired form. To eliminate an existential variable $x$, distribute over disjunctive normal form. Negated equalities split into two strict inequalities, negated inequalities become reversed non-strict inequalities and hence shifted strict inequalities, and a negated congruence modulo $m$ is a disjunction over the other $m-1$ residues. Pull out literals independent of $x$.

Move the $x$-terms to one side and change signs where necessary so that the coefficient of $x$ is positive. Choose a positive common multiple $p$ of the coefficients, taking $p\ge2$. Multiply each equation or inequality by the corresponding positive factor, and for a congruence multiply its modulus by the same factor. Replace $px$ by $y$ and require $y\equiv0\pmod p$. This is equivalent because precisely the multiples of $p$ occur as $px$.

A positive equation $y=t$ permits direct substitution. Otherwise the constraints are strict lower bounds $L_j<y$, strict upper bounds $y<U_i$, and congruences $y\equiv a_k\pmod{m_k}$. Combine two congruences at a time. With $g=\gcd(m,n)$, $P=\operatorname{lcm}(m,n)$ and $c(P/m)+d(P/n)=1$, their conjunction is equivalent to $a\equiv b\pmod g$ and $y\equiv c(P/m)a+d(P/n)b\pmod P$. Indeed the displayed combination differs from $a$ by $d(P/n)(b-a)$ and from $b$ by $c(P/m)(a-b)$, divisible respectively by $m,n$ under the compatibility condition. Conversely any common solution differs from the combination by a multiple of $P$. A modulus one compatibility test is always true.

Retain all compatibility tests outside the quantifier. The remaining congruence is $y\equiv a\pmod M$. If either kind of bound is absent, its arithmetic progression reaches arbitrarily far in the needed direction. Otherwise make a finite disjunction choosing a largest lower bound $L_j$ and a smallest upper bound $U_i$, with the respective comparison conditions. For that choice the exact remaining test is

$$\bigvee_{e=1}^{M}\bigl(L_j+e<U_i\ \wedge\ L_j+e\equiv a\pmod M\bigr).$$

Among these $M$ consecutive integers exactly one has the required residue, namely the least possible witness above $L_j$. This proves equivalence in both directions. The printed final display incorrectly uses a conjunction over residues and compares to an upper bound instead of the required residue expression. The corrected test above is a Boolean combination of basic formulas.

All choices, arithmetic operations and finite disjunctions are effective, and every new quantified auxiliary has been removed. Universal quantification follows by duality. This proves the lemma with the required free-variable inclusion.
