# Proof of Lemma 4.4 — descent of sections and the isomorphisms α and β

**Label:** Proof of Lemma 4.4 — descent of sections and the isomorphisms α and β

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch06-s04-kodaira-s-embedding-theorem.tex#L169)

For $n\ge2$, a section of $\pi^*F$ on the blow-up restricts over $Y\setminus S$ to a section on $X\setminus\{p\}$ via the inverse biholomorphism. In a holomorphic trivialization of $F$ near $p$ its coefficient is a holomorphic function on a punctured coordinate ball. Hartogs extension gives a unique holomorphic function on the whole ball. On overlaps extensions agree by uniqueness. This defines $\beta:H^0(Y,\pi^*F)\to H^0(X,F)$. The pullback of the extension agrees with the original section on the dense complement of $S$ and hence everywhere. The reverse composition is the identity by restriction. For $n=1$ the blow-up itself is an isomorphism, so no Hartogs argument is required.

Write a downstairs coefficient as $a(z)=a_0+\sum_jb_jz_j+O(|z|^2)$. On the chart $z_\alpha=u$, $z_j=uv_j$, its pullback is $a_0+u(b_\alpha+\sum_{j\ne\alpha}b_jv_j)+O(u^2)$. It belongs to $(u^2)$ exactly when $a_0=0$ and the affine linear polynomial in the $v_j$ is identically zero, forcing all $b_j=0$. Thus $\beta$ restricts to the isomorphism $\alpha$ between sections vanishing to order two on $S$ and sections in $m_p^2F$. The same calculation proves injectivity of the induced first-jet pullback.
