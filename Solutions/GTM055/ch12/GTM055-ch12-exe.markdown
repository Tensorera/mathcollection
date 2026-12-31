# Chapter 12 · E.

**Label:** E.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex02-problems.tex#L44-L50)

**Status:** Solved

Since $Se_n=\delta_ne_{n+1}$, two applications insert two initial zeros and give $(S^2x)_{n+2}=\delta_n\delta_{n+1}x_n$ for $n\ge0$. Hence $\|S^2\|=\sup_{n\ge0}|\delta_n\delta_{n+1}|$. More generally put $d_{n,m}=\prod_{j=0}^{m-1}\delta_{n+j}$. Induction using $(Sx)_{n+1}=\delta_nx_n$ gives $(S^mx)_k=0$ for $0\le k<m$ and $(S^mx)_{n+m}=d_{n,m}x_n$ for $n\ge0$. Thus $S^m$ is diagonal multiplication by $d_{n,m}$ followed by an isometric shift by $m$ places. Its norm is $\sup_{n\ge0}|d_{n,m}|$, with the upper bound by coordinatewise estimation and the reverse bound by testing every $e_n$.

For the bilateral shift the identical recurrence holds for all integers, giving $(T^mx)_{n+m}=d_{n,m}x_n$ for $n\in\mathbb Z$ without initial zeros. Reindexing preserves the norm, so $\|T^m\|=\sup_{n\in\mathbb Z}|d_{n,m}|$, including the two-factor formula at $m=2$. These arguments use coordinate identities and remain valid for $p=\infty$.
