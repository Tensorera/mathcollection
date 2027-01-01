# 15.4.1 (the inclusion in c₀)

**Label:** 15.4.1 (the inclusion in c₀)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM085/chapters/ch15-s04-counterexamples-concerning-the-parseval-formula-and-hausdorff-young-inequalities.tex#L6)

The inclusion $\mathcal FL^1\subset c_0$ follows from Riemann–Lebesgue. For a concrete witness of properness choose an infinite Sidon set $E=\{n_j\}$ and prescribe $a(n_j)=j^{-1/2}$, zero elsewhere. The sequence belongs to $c_0$. If it were the transform of $f\in L^1$, that function would be $E$-spectral, hence in $L^2$ by 15.3.1. Parseval would contradict $\sum j^{-1}=\infty$. Equivalently, equality with $c_0$ would make $\mathbb Z$ Sidon by 15.1.4(e), forcing all bounded data to be Fourier–Stieltjes transforms and every continuous function to have absolutely summable coefficients, both false.

**Source defect.** The printed even sequence $a_n=1/\log(2+|n|)$ is actually in $\mathcal FL^1$. To see this write $b_j=1/\log(2+j)$ for $j\geq0$. It is decreasing to zero and convex by differentiating twice. Thus $d_j=b_j-2b_{j+1}+b_{j+2}\geq0$. Telescoping gives $\sum_{j\geq k}(j+1-k)d_j=b_k$ since $j(b_j-b_{j+1})\to0$. In particular $\sum(j+1)d_j=b_0<\infty$. The series $\sum_{j\geq0}(j+1)d_jF_j$ converges in $L^1$ because the Fejér kernels have norm one. Its coefficient at $n$ equals $\sum_{j\geq|n|}(j+1-|n|)d_j=b_{|n|}$, proving the asserted correction.
