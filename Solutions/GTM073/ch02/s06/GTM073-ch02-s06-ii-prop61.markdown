# Proposition 6.1.

**Label:** Proposition 6.1.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ss06-classification-of-finite-groups.tex#L7-L21)

The leading condition on line 7 is corrupted and should read $q\nmid p-1$. On line 19 the possibility of $p$ Sylow $q$-subgroups requires $q\mid p-1$, and the conjugation exponents must be $r^j$ and $r^q$, respectively.

Let $|G|=pq$ with $p>q$. The number of Sylow $p$-subgroups divides $q$ and is one modulo $p$, so $P=\langle a\rangle$ of order $p$ is normal. Choose $b$ of order $q$. Since $P\cap\langle b\rangle=1$, every element has a unique expression $a^ib^j$ with $0\le i<p$ and $0\le j<q$. Write $bab^{-1}=a^r$. Induction gives $b^jab^{-j}=a^{r^j}$, so $r^q\equiv1\pmod p$.

If $r=1$ modulo $p$, the generators commute and the group is cyclic of order $pq$. Otherwise the residue $r$ has order $q$ in $\mathbf F_p^\times$, forcing $q\mid p-1$. Conversely, if $q\mid p-1$, Cauchy's theorem in $\mathbf F_p^\times$ gives a residue $s$ of order $q$. The semidirect product of $C_p$ by $C_q$ in which the generator $d$ acts on $c$ by $c\mapsto c^s$ has order $pq$ and is nonabelian.

To verify uniqueness, the $q$ distinct powers of $r$ exhaust the roots of $X^q-1$ in $\mathbf F_p$ by the polynomial root bound. Hence $s=r^t$ for some $1\le t<q$. Set $b_1=b^t$. It generates $\langle b\rangle$ and satisfies $b_1ab_1^{-1}=a^s$. In both groups the normal forms obey

$$(a^ib_1^j)(a^kb_1^l)=a^{i+s^jk}b_1^{j+l},$$

with the analogous formula for $c,d$. Thus the requested map $a^ib_1^j\mapsto c^id^j$ is well defined, multiplicative and bijective. All nonabelian possibilities are isomorphic to this one group, which is distinguished from the cyclic group by noncommutativity.
