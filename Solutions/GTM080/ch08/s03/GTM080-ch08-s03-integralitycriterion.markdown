# Algebraic Integers — finite generation criterion

**Label:** Algebraic Integers — finite generation criterion

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM080/chapters/ch08-s06-algebraic-integers.tex#L6)

If $f$ satisfies a monic polynomial $t^d+a_{d-1}t^{d-1}+\cdots+a_0$ with integer coefficients, then $f^d$ is an integral linear combination of $1,f,\ldots,f^{d-1}$. Repeated substitution expresses every higher power in their integral span. Therefore $\mathbb Z[f]$ is finitely generated as an abelian group.

Conversely suppose $\mathbb Z[f]$ is finitely generated additively. It is torsion-free because it lies in a characteristic-zero field, so it is free abelian of finite rank. Multiplication by $f$ preserves this group and has an integer matrix $A$ in an integral basis. Its characteristic polynomial $P(t)$ is monic with integer coefficients. Cayley–Hamilton gives $P(A)=0$. Applying this endomorphism to $1$ yields $P(f)=0$, proving that $f$ is an algebraic integer.
