# 32.1. Centerings.

**Label:** 32.1. Centerings.

[Source](../../../../ConvertedLatex%28EN%29/GTM046/chapters/ch09-s32-centerings-martingales-and-a-s-convergence.tex#L4-L107)

**Status:** Partial

Let $\mathcal F_n=\sigma(X_1,\ldots,X_n)$ and $E_{n-1}$ denote conditional expectation given the preceding field. For square-integrable terms put $D_n=X_n-E_{n-1}X_n$. Then $E(D_jD_k)=0$ for $j<k$ by conditioning, and $ED_n^2\le\operatorname{Var}X_n$ by orthogonal projection. If $M_k=\sum_{j\le k}D_j$, stopping at the first crossing of $|M_k|\ge a$ before $N$ gives $a^2P(\max_{k\le N}|M_k|\ge a)\le EM_N^2$ by the submartingale property of the square. Applied to tails this proves almost sure convergence whenever $\sum ED_n^2<\infty$, since the probability of a tail oscillation exceeding $2a$ then tends to zero for every rational $a>0$.

For truncations $Y_n=X_n1_{|X_n|<c}$ the three sufficient series are $\sum P(|X_n|\ge c)<\infty$, $\sum E(Y_n-E_{n-1}Y_n)^2<\infty$, and almost sure convergence of $\sum E_{n-1}Y_n$. The first Borel–Cantelli lemma removes the truncations and the preceding argument treats the centered series. Applying the same argument to $D_n/b_n$ for positive $b_n\uparrow\infty$ and using Kronecker's lemma proves stability when $\sum\operatorname{Var}(X_n)/b_n^2<\infty$.

A conditional median $m_n$ can be chosen as the lower conditional half-quantile by taking an infimum over rational thresholds. The two conditional half-mass inequalities imply $|m_n-a|^p\le2E_{n-1}|X_n-a|^p$ for predictable $a$ and $p>0$, by using the half-line beyond the median on the side away from $a$. Thus the centering bounds transfer with fixed constants, although median residuals need not have zero conditional mean.

The invitation asks for a complete transcription of Chapter V, which is outside this volume. These arguments establish the core extensions in the present section, without claiming an exhaustive transcription.
