# 18.2.2. Example (M. I. Kargapolov). The finite-support contradiction.

**Label:** 18.2.2. Example (M. I. Kargapolov). The finite-support contradiction.

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch06-s18-ss02-the-normalizer-condition.tex#L32)

**Status:** Solved

Choose $\beta<\gamma$ with the countably infinite subgroup $H_\omega\le G_\beta$, using the countable supremum of the stages containing its elements. We prove $H_\lambda\le G_\beta$ for $\omega\le\lambda\le\nu$. A limit step follows by taking unions.

At a successor step assume $H_{\lambda-1}\le G_\beta$ and suppose $h\in H_\lambda\setminus G_\beta$. The least stage containing $h$ is a successor $\alpha$, since a limit stage is a union. Put $T=G_{\alpha-1}$. Then $G_\beta\le T$ and $h=bf$ with $b\in T$ and a nonidentity finitely supported base function $f\in C_p^{(T)}$.

For $x\in H_{\lambda-1}$, both $x^b$ and $x^{bf}=x^h$ lie in $T$, the latter because $H_{\lambda-1}\trianglelefteq H_\lambda$. Thus $[x^b,f]=(x^b)^{-1}x^{bf}\in T$. Its projection to the active group is trivial, so it also belongs to the base. The intersection is trivial, giving $[x^b,f]=1$.

Consequently the infinite subgroup $H_{\lambda-1}^b$ fixes $f$ under regular translations of $T$. Such translations preserve its finite nonempty support $S$. For any fixed $s\in S$ the map sending a stabilizing translation to the image of $s$ is injective, because the action is regular, and its image is contained in $S$. The stabilizer must therefore be finite, a contradiction.

This proves the successor step. At $\nu$ it would give $G_\gamma=H_\nu\le G_\beta$, contrary to their cardinalities. Hence this locally nilpotent group fails the normalizer condition.
