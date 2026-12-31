# Theorem 4.33 (Rohlin)

**Label:** Theorem 4.33 (Rohlin)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s10-remarks.tex#L16-L30) · [Definition 4.13](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch04-s09-bernoulli-automorphisms-and-kolmogorov-automorphisms.tex#L76-L86)

Let $\mathcal K$ witness the Kolmogorov property, let $U=U_T$, $H=L^2(\mathcal K)$, and $V=H\ominus UH$. We use the standing assumption that the measure algebra is nontrivial.

**(a) Atomlessness.** Suppose $C$ is an atom of $\mathcal K$ of positive measure. For every $j>0$, $T^jC$ is an atom of $T^j\mathcal K$, an algebra containing $\mathcal K$. Its intersection with $C$ therefore either has zero measure or has the full measure of $T^jC$. In the latter case equal masses imply $T^jC=C$ modulo zero. Some such intersection must be positive, since otherwise all positive translates would be pairwise disjoint modulo zero with the same positive mass. Fix a period $j$ modulo zero. For every $n$ choose $r$ with $rj\ge n$. Then $C=T^{-rj}C$ modulo zero, so its class belongs to every decreasing algebra $T^{-n}\mathcal K$. A common tail representative exists by taking the lower limit of these representatives along $r\to\infty$. Tail triviality forces $m(C)=1$. This makes $\mathcal K$ trivial modulo zero, contradicting its generating condition. Thus $\mathcal K$ is nonatomic, and so is $T^{-1}\mathcal K$.

**(b) Orthogonal decomposition.** We have $UH=L^2(T^{-1}\mathcal K)\subseteq H$. For integers $i<j$, $U^iV$ is orthogonal to $U^{i+1}H$, which contains $U^jV$. Iterating $H=V\oplus UH$ gives $H=(\bigoplus_{j=0}^{m}U^jV)\oplus U^{m+1}H$. The intersection of the decreasing spaces $U^nH$ consists of constants by tail triviality and the decreasing conditional-expectation theorem. Thus $H=\mathbb C1\oplus\bigoplus_{j\ge0}U^jV$. The union of $U^{-n}H$ is dense in $L^2$ by the increasing generating condition and Lemma 4.6. Translating the decomposition and taking closure yields

```math
L^2(m)=\mathbb C1\oplus\bigoplus_{j\in\mathbb Z}U^jV.
```

**(c) Infinite multiplicity.** Strict inclusion of $T^{-1}\mathcal K$ in $\mathcal K$ modulo zero gives $V\ne0$. Choose $0\ne g\in V$ and let $w=E(|g|^2\mid T^{-1}\mathcal K)$. It is nonnegative with positive integral, so $D=\{w>0\}$ has positive measure. By atomlessness of $T^{-1}\mathcal K$ choose disjoint positive-measure sets $D_r$ inside $D$ in this algebra. Then $g_r=\chi_{D_r}g$ lies in $H$ and is orthogonal to $UH$, since for every $v\in UH$ one has $\langle g_r,v\rangle=\langle g,\chi_{D_r}v\rangle=0$. Its squared norm is $\int_{D_r}w\,dm>0$. These disjointly supported vectors are mutually orthogonal, proving infinite dimension.

The countable basis assumption gives separability of $L^2$, so $V$ has a countably infinite orthonormal basis $(f_r)_{r\ge1}$. The decomposition proves that $1$ together with $U^jf_r$ for all $j\in\mathbb Z,r\ge1$ is an orthonormal basis. This is countable Lebesgue spectrum. The infinite direct sum also supplies the missing limiting indices in line 22 of the source proof.
