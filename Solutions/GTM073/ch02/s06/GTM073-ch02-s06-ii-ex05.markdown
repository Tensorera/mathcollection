# 5.

**Label:** 5.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ex06-exercises.tex#L35-L37)

(a) Use additive notation in $\mathbf Z_4$ and choose $a=((123),2)$ and $b=((12),1)$ in $S_3\times\mathbf Z_4$. Their orders are six and four. We have $a^3=b^2=(e,2)$, and conjugating the three-cycle by $(12)$ reverses it, while $2=-2$ modulo four. Hence $bab^{-1}=a^{-1}$.

The relations reduce every word in $a,b$ to $a^ib^j$ with $0\le i<6$ and $0\le j<2$. The six powers of $a$ are distinct and $b\notin\langle a\rangle$ because its first coordinate is odd. The two cosets therefore supply twelve distinct elements. Their group $T$ is nonabelian because $a\ne a^{-1}$.

(b) In any group satisfying the stated hypotheses, the same reduction gives the twelve normal forms. They are distinct since the group has order twelve and they exhaust it. Multiplication is determined uniquely by

$$(a^ib^j)(a^kb^l)=a^{i+(-1)^jk+3\lfloor(j+l)/2\rfloor}b^{(j+l)\bmod2}$$

for $j,l\in\{0,1\}$, reducing the first exponent modulo six. The constructed group has precisely this rule. Sending corresponding normal forms to one another therefore gives a bijective homomorphism onto $T$.
