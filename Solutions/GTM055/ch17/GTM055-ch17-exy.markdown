# Chapter 17 · Y.

**Label:** Y.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex07-problems.tex#L300-L320)

**Status:** Solved

A totally bounded set is bounded by a finite cover with unit balls, so total boundedness of $K(B_E)$ implies boundedness of the linear map. Every bounded set lies in $rB_E$ for some $r>0$, and subsets and dilates of totally bounded sets are totally bounded. Completeness of the target makes the closure of such an image compact, so every bounded sequence has an image subsequence converging in the target. Conversely if $K(B_E)$ were not totally bounded, some $\varepsilon>0$ would allow successive choices of image points at pairwise distance at least $\varepsilon$. Their preimages in the unit ball contradict the sequence criterion.

(i) If $\alpha\ne0$ and $\alpha I-K$ is not bounded below, choose unit $x_n$ with $(\alpha I-K)x_n\to0$. Pass to a subsequence with $Kx_n\to y$. Then $x_n\to y/\alpha$ and $\|y\|=|\alpha|$. Continuity gives $Ky=\alpha y$, so $\alpha$ is an eigenvalue. If instead $\alpha I-K$ is bounded below, its range is closed by completeness and it is injective. For $\alpha\in\sigma(K)$ that range must be proper, as surjectivity would give a bounded inverse. Hahn–Banach yields a nonzero functional annihilating the range, an eigenvector of $K^*$ with eigenvalue $\alpha$. A nonzero scalar operator cannot be compact in infinite dimension, since the unit ball is not totally bounded. Thus a compact operator without nontrivial hyperinvariant subspaces is either zero or nonscalar with both point spectra empty by Problem X. Its spectrum has no nonzero point, so its spectral radius is zero.

(ii) Choose $u$ with $Ku\ne0$ and scale to $x_0$ with $\|x_0\|>1$ and $\|Kx_0\|>1$. Then $U=x_0+B_E^\circ$ avoids zero and $D=\overline{K(U)}$ is compact and lies in the closed unit ball about $Kx_0$, since $\|K\|=1$. Hence $0\notin D$. By Problem X the commutant is transitive, so for every nonzero $x$ some $T\in\{K\}'$ satisfies $Tx\in U$. The open sets $W_T=T^{-1}(U)$ cover $D$. Extract a finite subcover corresponding to $T^{(1)},\ldots,T^{(p)}$.

Starting with $y_0=x_0\in U$, select $T_n$ from this finite family with $Ky_{n-1}\in W_{T_n}$ and put $y_n=T_nKy_{n-1}\in U$. Thus $y_n=P_nx_0$ as required. Each $T_j$ commutes with $K$, so $P_n=T_n\cdots T_1K^n$. With $M=\max(1,\max_i\|T^{(i)}\|)$ and $\varepsilon_0=\|x_0\|-1>0$ we get

$$0<\varepsilon_0\le\|y_n\|\le M^n\|K^n\|\|x_0\|.$$

Taking $n$th roots gives $\liminf_n\|K^n\|^{1/n}\ge1/M>0$.

(iii) If a nonzero compact operator had no nontrivial hyperinvariant subspace, normalize it by dividing by its norm. This preserves compactness and the commutant. Part (i) gives spectral radius zero, whereas (ii) and the spectral radius formula give a strictly positive radius. The contradiction proves the assertion.
