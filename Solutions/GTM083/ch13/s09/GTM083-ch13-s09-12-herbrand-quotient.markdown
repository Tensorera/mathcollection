# 13.12

**Label:** 13.12

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch13-s09-ex01-exercises.tex#L108)

## Solution

Take $\Lambda=\mathbb Z_p[[T]]$ with $T=\gamma_0-1$. Then $M^\Gamma=\ker T$ and $M_\Gamma=\operatorname{coker}T$.

**(a)** For finite $M$, the first isomorphism theorem gives $|M|=|M^\Gamma|\,|TM|$, while the quotient formula gives $|M|=|M_\Gamma|\,|TM|$. Hence $Q(M)=1$.

**(b)** Applying the snake lemma to multiplication by $T$ on the given short exact sequence gives

$$0\to A^\Gamma\to B^\Gamma\to C^\Gamma\to A_\Gamma\to B_\Gamma\to C_\Gamma\to0.$$

If the two groups associated with any two modules are finite, exactness expresses each remaining group as an extension of finite subquotients of its neighbors, so it is finite. The alternating product of the orders in this exact sequence is one. Rearrangement yields $Q(B)=Q(A)Q(C)$.

**(c)** If $Tg\in(f)$, write $Tg=fh$. The condition $f(0)\ne0$ implies $T\nmid f$. Since $(T)$ is prime, $T\mid h$, and cancellation gives $g\in(f)$. Thus the invariant subgroup is zero. Coinvariants are $\Lambda/(f,T)=\mathbb Z_p/(f(0))$, of order $p^{v_p(f(0))}$. Hence $Q(M)=p^{-v_p(f(0))}=|f(0)|_p$.

**(d)** For a finite direct sum the kernel and cokernel are the corresponding sums. Therefore $Q(\bigoplus_i\Lambda/(f_i))=\prod_i|f_i(0)|_p$ when all the constant terms are nonzero.

**(e)** A pseudo-isomorphism has finite kernel and cokernel. Apply (a) and (b) to the exact sequences through its image. These finite errors contribute quotient one. With $F=\prod_i f_i$, part (d) gives $Q(M)=|F(0)|_p$.

**(f)** Take odd $i\not\equiv1\pmod{p-1}$ and $M=\varepsilon_iX$ in the cyclotomic tower over $\mathbb Q(\zeta_p)$. Proposition 13.22 identifies $M_\Gamma$ with $\varepsilon_iA_0$. The Main Conjecture identifies its characteristic series up to a unit with the series whose constant term is $L_p(0,\omega^{1-i})=-B_{1,\omega^{-i}}$. The Bernoulli number is nonzero by odd-character nonvanishing. Thus (e) gives

$$|\varepsilon_iA_0|=|M^\Gamma|\,|B_{1,\omega^{-i}}|_p^{-1}\ge |B_{1,\omega^{-i}}|_p^{-1}.$$

The analytic relative class number formula is $h^-=2p\prod_{\eta\text{ odd}}(-B_{1,\eta}/2)$ for this prime conductor. The factor $B_{1,\omega^{-1}}$ has valuation $-1$ by Exercise 7.6(a), canceling the external factor $p$. The remaining Bernoulli numbers are $p$-integral by Exercise 7.5. Hence the product of the right-hand sides over the indicated $i$ equals the order of the full minus $p$-class group. The product of the left-hand sides is at most that order because the eigenspaces are direct summands. All inequalities must therefore be equalities, proving the formula without first determining $M^\Gamma$.

## Source note

Part (f) needs the qualification in the [application following the Main Conjecture](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch13-s06-the-main-conjecture.tex#L225): $i$ is odd and $i\not\equiv1\pmod{p-1}$. For $i=1$ the proposed right side would be $p^{-1}$, which cannot be the order of a group. Part (d) uses finite direct sums as in the structure theorem.
