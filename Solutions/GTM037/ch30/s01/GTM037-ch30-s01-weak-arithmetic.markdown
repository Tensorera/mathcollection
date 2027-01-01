# Weak arithmetic — The predecessor-chain argument

**Label:** Q^w — categoricity and upward Löwenheim–Skolem

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s01-weak-second-order-logic.tex#L22)

**Status:** Solved

The printed categoricity argument overlooks cycles. Adjoin $e$ to $\omega$, set $s(e)=e$, make $e$ absorbing for addition, and define a product involving $e$ to be $e$ except that multiplication by zero always gives zero. Leave arithmetic on $\omega$ unchanged. Successor is injective, misses zero and reaches every nonzero element. For addition the successor recursion at $e$ reads $e=s(e)$. For multiplication at second argument $e$ it reads $0=0+0$ when the first argument is zero and $e=e+x$ otherwise. With first argument $e$ and finite second argument the recursion gives zero initially and $e$ at every positive step. Thus the axioms of 14.17 hold. Finite initial segments witness the extra axiom for natural numbers and $\{e\}$ witnesses it for $e$.

One repair adds $C=\forall F(\exists x F(x)\to\exists x(F(x)\land\neg F(sx)))$. This excludes every finite successor cycle and holds on $\omega$. In any repaired model the predecessor chain from $a$ lies in its finite predecessor-closed witness. It must hit zero, since repetition would yield a cycle. Hence $g(n)=s^n0$ is onto. Induction identifies $g(n)$ with the numeral value. Injectivity follows by cancelling successors and using that zero is outside their range. Induction on the second argument using the two recursions proves $g(m+n)=g(m)+g(n)$ and $g(mn)=g(m)g(n)$. Thus the repaired finite theory has exactly the standard model up to isomorphism, proving failure of upward Löwenheim–Skolem.
