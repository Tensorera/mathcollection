# GTM176 · Problem 3-9

- **Statement:** [ch03-s09-ex01-problems.tex](../../../../ConvertedLatex%28EN%29/GTM176/chapters/ch03-s09-ex01-problems.tex)
- **Status:** Solved
- **Statement issue:** $G$ must be connected (or $dV_g$ replaced by the Riemannian density). For $G=O(2)$ with a left-invariant orientation, right translation by a reflection $\varphi$ takes $dV_g$ to $-dV_g$, since $\det\mathrm{Ad}(\varphi)=-1$

Let $G$ be compact and connected. $dV_g$ is left-invariant: $L_\varphi$ is an orientation-preserving isometry (Exercise 2.42).

Let $\varphi\in G$. $R_\varphi$ commutes with left translations, so $R_\varphi^\ast dV_g$ is again a left-invariant $n$-form. The space of left-invariant $n$-forms is one-dimensional, so $R_\varphi^\ast dV_g=c(\varphi)\thinspace dV_g$ with a number $c(\varphi)\neq0$. From $R_{\varphi\psi}=R_\psi\circ R_\varphi$, $c(\varphi\psi)=c(\varphi)c(\psi)$, and $c$ is continuous (it is smooth: $c(\varphi)=\det\mathrm{Ad}(\varphi^{-1})$). So $c:G\to\mathbb R^\ast$ is a continuous homomorphism. $c(G)$ is a compact connected subgroup of $\mathbb R^\ast$ containing $1$; the only compact subgroups of $\mathbb R^\ast$ are $\lbrace 1\rbrace$ and $\lbrace \pm1\rbrace$, so $c\equiv1$. So $dV_g$ is right-invariant.

(For a compact group which is not connected the argument gives $|c|\equiv1$, so the Riemannian density is bi-invariant.) $\blacksquare$
