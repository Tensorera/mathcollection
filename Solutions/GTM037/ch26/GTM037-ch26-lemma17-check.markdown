# Lemma 26.17. — Splitting corresponding ordinal intervals

**Label:** Lemma 26.17.

[Source](../../../ConvertedLatex%28EN%29/GTM037/chapters/ch26-elementary-classes-and-elementary-equivalence.tex#L405)

**Status:** Solved

Use the tuple-length indexing correction in 26.16. At level zero the order and equality pattern of the named points gives the required isomorphism. Suppose the assertion proved at level $m$, and put $\lambda=\omega^m$, $\Lambda=\lambda\omega$. A repeated point is matched by the corresponding old point. Otherwise take the adjacent marked endpoints surrounding the new point, using zero and the ordinal endpoint as markers. Write their gaps as $d,e$ and the split in the first as $d=u+v$ with both summands positive. If $d=e$, copy the split.

Otherwise $d=\Lambda p+r$, $e=\Lambda q+r$ with $p,q>0$ and $r<\Lambda$. If $u\ge\Lambda p$, write $u=\Lambda p+t$ with $t<r$ and choose $u'=\Lambda q+t$. Then the remaining gap equals $v$, while the two initial gaps agree modulo $\lambda$ and are large. If $u<\Lambda p$, take $u'=u$ for $u<\lambda$, and otherwise take $u'=\lambda+(u\bmod\lambda)$. This is positive and below $\Lambda\le\Lambda q$. The two initial gaps satisfy the level-$m$ test. Each remaining gap consists of a nonzero multiple of $\Lambda$ followed by $r$, because the distance from an interior point of a $\Lambda$-block to its end is $\Lambda$. Hence they too satisfy that test.

For nonadjacent endpoints the same comparison follows by adding corresponding adjacent gaps. The level-$m$ gap relation is preserved by addition. An added large right summand absorbs the left remainder below $\lambda$, and equal small right summands add equally to equal remainders. For $m=0$ only positivity matters. Thus the extended tuples satisfy $\sim_m$. The induction hypothesis applies, and symmetry gives the reverse extension. This proves $\equiv_{m+1}$.
