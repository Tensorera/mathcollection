# Proposition 12.28 — Dimension bound (2)

**Label:** Proposition 12.28 (2)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch12-chapter-12-cylindric-algebras.tex#L421)

**Status:** Solved

We prove the stronger inclusion $\Delta h\psi\subseteq\{i:v_i\text{ occurs freely in }\psi\}$. For an equality atom use 12.8(ii) and $d_{ii}=1$. For an $m$-ary relation atom, the assigned element initially has support inside $\{0,\ldots,m-1\}$. The first block of substitutions in 12.28 moves these coordinates to distinct fresh indices. Repeated use of 12.8(vii) bounds the intermediate support by the fresh indices. The second block moves them to the actual argument indices, so repetitions among arguments cause no difficulty.

Negation preserves the dimension set by 12.8(iv). Disjunction and conjunction introduce no index outside the union of their children's sets by (iii) and (v). Finally $h(\forall v_i\theta)=-c_i(-h\theta)$ has dimension set contained in $\Delta h\theta\setminus\{i\}$ by (iv) and (vi). These cases prove the inclusion.

In particular if $v_i$ is absent from $\psi$, then $c_i(-h\psi)=-h\psi$, and $h(\psi\to\forall v_i\psi)=-h\psi+h\psi=1$. The existential equality axiom has value $c_i d_{ij}=1$ by 12.4(x).
