# GTM039 · 1.5.A

- **Statement:** [ch01-s05-ex01-exercises.tex](../../../../ConvertedLatex%28EN%29/GTM039/chapters/ch01-s05-ex01-exercises.tex)
- **Status:** Solved

**$A/J$.** Let $K\ne A/J$ be an ideal of $A/J$ and $K'$ its inverse image in $A$. Then $(A/J)/K\cong A/K'$ and $K'\ne A$, so $\mathop{\mathrm{CCR}}((A/J)/K)\ne0$. So $A/J$ is GCR.

**$J$.** Let $\lbrace J_\alpha:0\le\alpha\le\alpha_0\rbrace$ be the composition series of $A$ from Theorem 1.5.5, with CCR quotients $J_{\alpha+1}/J_\alpha$. Let $K_\alpha=J\cap J_\alpha$. These are ideals in $J$, increasing with $\alpha$, $K_0=0$ and $K_{\alpha_0}=J$.

*Limit ordinals.* Let $\beta$ be a limit ordinal and $x\in K_\beta$. By Exercise 1.3.A, $J/(J\cap J_\alpha)\cong(J+J_\alpha)/J_\alpha$ isometrically, so $\mathop{\mathrm{dist}}(x,K_\alpha)=\mathop{\mathrm{dist}}(x,J_\alpha)$ for $x\in J$. As $x\in J_\beta$, this distance tends to $0$ along $\alpha\lt \beta$. So $K_\beta$ is the closure of $\bigcup_{\alpha\lt \beta}K_\alpha$.

*Quotients.* The map $K_{\alpha+1}\to J_{\alpha+1}/J_\alpha$ has the kernel $K_{\alpha+1}\cap J_\alpha=K_\alpha$, and its image is an ideal of $J_{\alpha+1}/J_\alpha$. So $K_{\alpha+1}/K_\alpha$ is isomorphic to an ideal of a CCR algebra. An ideal $I$ of a CCR algebra $C$ is CCR: every irreducible representation of $I$ extends to an irreducible representation of $C$ (Theorem 1.3.4), which consists of compact operators.

Omitting repetitions ($K_{\alpha+1}=K_\alpha$) and renumbering we get a composition series of $J$ with CCR quotients. By the converse part of Theorem 1.5.5, $J$ is GCR. $\blacksquare$
