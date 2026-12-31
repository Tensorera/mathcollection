# Chapter 12 · F.

**Label:** F.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part02-ex02-problems.tex#L57)

**Status:** Solved

The stated closed subspace is $M\subset\ker T$. The natural general factorization is through $E/M$; the source writes $E/\mathcal K$, which can also be read as the special case of quotient by the kernel when that kernel is closed. Put $\widehat T([x])=Tx$ and $\pi(x)=[x]$. This is well-defined and linear because $T$ vanishes on $M$.

If $T$ is bounded, then $\|\widehat T([x])\|=\|T(x+z)\|\le\|T\|\|x+z\|$ for every $z\in M$. Taking the infimum gives $\|\widehat T\|\le\|T\|$. Conversely $T=\widehat T\pi$ and $\|\pi x\|\le\|x\|$ imply boundedness and the reverse norm inequality when $\widehat T$ is bounded. Thus the norms agree.

The projection is continuous, open and onto by 11H. If $\widehat T$ is open, so is its composition with $\pi$. If $T$ is open and $V$ is open in the quotient, then $\widehat T(V)=T(\pi^{-1}(V))$ is open. This argument also holds for the quotient topology by an arbitrary kernel. Without closedness the corresponding quotient distance can be only a pseudometric, a distinction relevant if $T$ is initially unbounded.
