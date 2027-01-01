# XVII. Notes 3.

**Label:** XVII. Notes 3.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM075/chapters/ch17-s01-notes.tex#L11-L25) · [Weight-string calculation](../../../../ConvertedLatex%28EN%29/GTM075/chapters/ch17-semisimple-lie-algebras.tex#L397-L433)

Let $a=\delta_\alpha$ and $b=\delta^\alpha$ be the consecutive downward and upward lengths from $\delta$. The string identity is $\delta(H_\alpha)=a-b$. It applies to finite-dimensional modules by complete reducibility, or directly by restriction to the root $\mathfrak{sl}_2$. In the latter description, the sum of all weight spaces on the line $\delta+\mathbb Z\alpha$ is a finite-dimensional $\mathfrak{sl}_2$-module. Each simple summand has $H_\alpha$-weights $-m,-m+2,\dots,m$. All summands on this line have the same parity, since the eigenvalue at index $k$ is $\delta(H_\alpha)+2k$. Their finite strings are therefore nested, giving a single interval and the stated identity.

Alternatively use the trace argument in the note. If indices $k>b$ occur, all such indices are at least $b+2$, because the weight at $b+1$ is missing. Their weight spaces have direct sum stable under the positive and negative root operators, as lowering cannot cross that gap. On this sum $H_\alpha=[e_\alpha,f_\alpha]$ has trace zero. Yet each eigenvalue $a-b+2k$ is an integer at least $a+b+4>0$, so its multiplicity-weighted sum cannot vanish in characteristic zero. This excludes the upper tail. If any $k<-a$ occurs, the index $-a-1$ is missing, and the lower tail is likewise stable. Every eigenvalue there is at most $a-b-2a-4=-a-b-4<0$, contradicting zero trace again. Hence every index lies in $[-a,b]$.
