# Theorem 4.12 (i)–(vii)

**Label:** Theorem 4.12 (i)–(vii)

**Status:** Partial

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s05-properties-of-h-t-a-and-h-t.tex#L12-L96)

**Source defect.** Lines 21–39 contain unreadable formulas and missing hypotheses for parts (iii)–(vii). The numbered proof on lines 54–94 identifies the following properties. They are proved here without claiming to recover every symbol of the damaged statement.

Write $\mathcal A_n=\bigvee_{i=0}^{n-1}T^{-i}\mathcal A$ and define $\mathcal C_n$ similarly.

**(i)** Entropy subadditivity and preservation under inverse images give $H(\mathcal A_n)\le\sum_{i=0}^{n-1}H(T^{-i}\mathcal A)=nH(\mathcal A)$. Divide by $n$ and take limits to obtain $h(T,\mathcal A)\le H(\mathcal A)$.

**(ii)** The length-$n$ block of the joined algebra is $\mathcal A_n\vee\mathcal C_n$. Its entropy is at most $H(\mathcal A_n)+H(\mathcal C_n)$. Normalization gives $h(T,\mathcal A\vee\mathcal C)\le h(T,\mathcal A)+h(T,\mathcal C)$.

**(iii)** Inclusion $\mathcal A\subseteq\mathcal C$ implies $\mathcal A_n\subseteq\mathcal C_n$. Monotonicity of partition entropy and passage to the limit give $h(T,\mathcal A)\le h(T,\mathcal C)$.

**(iv)** By the chain rule and conditional subadditivity,

```math
H(\mathcal A_n)\le H(\mathcal C_n)+H(\mathcal A_n\mid\mathcal C_n)\le H(\mathcal C_n)+\sum_{i=0}^{n-1}H(T^{-i}\mathcal A\mid T^{-i}\mathcal C)=H(\mathcal C_n)+nH(\mathcal A\mid\mathcal C).
```

The second inequality uses that $\mathcal C_n$ contains every $T^{-i}\mathcal C$. Thus $h(T,\mathcal A)\le h(T,\mathcal C)+H(\mathcal A\mid\mathcal C)$.

**(v)** The length-$n$ block of $T^{-1}\mathcal A$ is $T^{-1}\mathcal A_n$, whose entropy equals $H(\mathcal A_n)$. Therefore $h(T,T^{-1}\mathcal A)=h(T,\mathcal A)$, and iteration gives the same result for any nonnegative preimage power.

**(vi)** For fixed $k\ge0$, put $\mathcal D=\bigvee_{i=0}^kT^{-i}\mathcal A$. Its length-$n$ block is $\mathcal A_{n+k}$. Consequently $H(\mathcal D_n)/n=((n+k)/n)H(\mathcal A_{n+k})/(n+k)\to h(T,\mathcal A)$. This also corrects the off-by-one normalization in the source proof.

**(vii)** If $T$ is invertible and $k\ge0$, the $k$th preimage of $\bigvee_{i=-k}^k T^{-i}\mathcal A$ is $\bigvee_{i=0}^{2k}T^{-i}\mathcal A$. Parts (v) and (vi) give the same entropy rate as $\mathcal A$. More generally shifting any finite consecutive integer interval to start at zero gives the same conclusion for its nonempty join.

These arguments establish all seven properties identifiable from the numbered proof. The precise original quantifiers in the damaged displays remain unavailable.
