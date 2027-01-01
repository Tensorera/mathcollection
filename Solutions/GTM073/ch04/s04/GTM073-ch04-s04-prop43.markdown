# Proposition 4.3.

**Label:** Proposition 4.3.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch04-ss04-hom-and-duality.tex#L41-L51)

Write $q:B\to C$ for the map printed as both $\xi$ and $\zeta$. Suppose $A\xrightarrow\theta B\xrightarrow q C\to0$ is exact. For every $D$, precomposition by $q$ is injective because $q$ is onto. Since $q\theta=0$, each composite $hq$ vanishes on $\operatorname{Im}\theta$. Conversely, if $f:B\to D$ satisfies $f\theta=0$, it kills $\ker q=\operatorname{Im}\theta$. Define $h(q(b))=f(b)$. Surjectivity defines $h$ on all of $C$, and two lifts differ by an element of $\ker q$, proving well-definedness. The formula preserves sums and scalars, and $hq=f$. This proves exactness of the Hom sequence.

Conversely suppose the Hom sequence is exact for every $D$. Take $D=C/\operatorname{Im}q$. Its projection $p$ satisfies $pq=0$, so injectivity of precomposition gives $p=0$, proving $q$ onto. Taking $D=C$ and applying the composite of induced maps to $1_C$ gives $q\theta=0$, hence $\operatorname{Im}\theta\subseteq\ker q$. Finally take $D=B/\operatorname{Im}\theta$ with projection $u$. Since $u\theta=0$, exactness gives $u=hq$ for some $h:C\to D$. Every $b\in\ker q$ thus satisfies $u(b)=0$, so $b\in\operatorname{Im}\theta$. This proves the reverse inclusion and completes the equivalence.
