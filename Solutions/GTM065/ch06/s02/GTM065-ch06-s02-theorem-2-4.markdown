# Theorem 2.4 — Kodaira and Nakano vanishing

**Label:** Theorem 2.4 — Kodaira and Nakano vanishing

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch06-s02-kodaira-s-vanishing-theorem.tex#L141)

First prove (b). Choose a metric on the negative line bundle $E$ with $i\Theta_E<0$ by applying Proposition 2.2 to $E^*$ and dualizing. Then $\Omega=-(i/2)\Theta_E$ is a Kähler form. Let $L$ denote wedge multiplication by $\Omega$ and $\Lambda=L^*$. For a harmonic $E$-valued $(p,q)$-form $\xi$, subtract the second inequality of Proposition 2.5 from the first. Substitution of $(i/2)\Theta_E\wedge=-L$ gives $(([\Lambda,L])\xi,\xi)\le0$. The fibrewise Lefschetz commutator acts by $n-p-q$, so $(n-p-q)\|\xi\|^2\le0$. For $p+q<n$ this forces $\xi=0$. Dolbeault harmonic representation therefore gives $H^q(X,\Omega^p(E))=0$.

For (a), put $F=K\otimes E^*=(E\otimes K^*)^*$. The hypothesis makes $F$ negative. For $1\le q\le n$, Serre duality identifies $H^q(X,\mathcal O(E))^*$ with $H^{n-q}(X,\mathcal O(F))$. Part (b) for $p=0$ makes the latter vanish because $n-q<n$. For $q>n$ the Dolbeault complex already has no such degree. This proves (a) in the entire requested range.
