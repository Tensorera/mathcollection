# 3.5

**Label:** 3.5

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM083/chapters/ch03-s01-ex01-exercises.tex#L33)

## Solution

**(a)** The units modulo eight are generated independently by $-1$ and $5$, both of order two. A character has exact conductor eight precisely when it is nontrivial on the kernel $\{1,5\}$ of reduction modulo four. Thus assign $5\mapsto-1$ and choose either sign for $-1$, obtaining one character of each parity.

**(b)** The units modulo four form a group of order two, and the units modulo an odd prime form a cyclic group of even order. Each has a unique nontrivial character of order two. It cannot descend to a proper divisor because the smaller unit groups in these cases are trivial.

**(c)** For a fundamental discriminant the odd part is squarefree and the two-adic exponent is $0,2$ or $3$. By the Chinese remainder theorem a character of exact conductor $|D|$ must have full conductor at each local factor. Parts (a) and (b) leave exactly one choice except at eight, where the two choices have opposite parity. Multiplication by the fixed odd part preserves their opposite parities.

**(d)** For odd absolute discriminant only the sign giving $D\equiv1\pmod4$ is possible. If $v_2(D)=2$, the odd radicand $D/4$ must be $3$ modulo four, again fixing the sign. If $v_2(D)=3$, either sign of the even squarefree radicand $D/4$ works, yielding one real and one imaginary field. Other exponents or nonsquarefree odd parts cannot occur. A signed discriminant determines the field $\mathbb Q(\sqrt D)$ uniquely.

**(e)** Write $D$ as the product of the odd prime discriminants $p^*=(-1)^{(p-1)/2}p$ and possibly $-4,8$ or $-8$. Their square roots belong to the respective cyclotomic fields of moduli $p,4,8$ by Exercises 2.1 and 2.2. Each odd factor gives the nontrivial quadratic character modulo $p$, and $i$ gives the nontrivial one modulo four. For $\sqrt{\pm2}$ the automorphism of exponent five modulo eight changes its sign, proving conductor eight. Multiplying the square roots gives $\sqrt D$ in $\mathbb Q(\zeta_{|D|})$, whose action character has conductor $|D|$ by coprimality. If the same field lay in $\mathbb Q(\zeta_n)$, the action on $\sqrt D$ in the common cyclotomic compositum would factor through modulus $n$. Its conductor would divide $n$, excluding $n<|D|$.
