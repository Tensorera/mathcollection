# 6.1.1. Examples. (II).

**Label:** 6.1.1. Examples. (II).

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch02-s06-ss01-the-holomorph.tex#L44) · [Compatible exponents](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch02-s05-ss01-definitions.tex#L104)

**Status:** Solved

Interpret $ps_n$ as the injective map $\mathbf Z_{p^n}\to\mathbf Z_{p^{n+1}}$ taking $[a]$ to $[pa]$. Choose compatible primitive roots $\varepsilon_{n+1}^p=\varepsilon_n$ as in the source. For a thread $s$ define $F(s)=\varepsilon_n^{s_n}$ at any occupied position. The transition rule makes this independent of $n$.

Conversely, for $x\in\mathbf C_{p^\infty}$ take the least positive $n$ for which $x\in\mathbf C_{p^n}$ and record its unique exponents relative to $\varepsilon_m$ for every $m\ge n$. The transition rule holds and no earlier occupied position is possible. This construction is inverse to $F$, because a predecessor under the injective transition map, if it exists, is unique. For $x=1$ the result is the all-zero thread with no blanks.

At any common occupied position the componentwise sum represents $F(s)F(t)$. Filling blanks backwards exactly recovers the unique thread for that product. Thus the sum is well defined and $F$ transports the abelian group law to the threads, proving the group assertion and isomorphism.

An automorphism represented by compatible unit residues $u_n$ acts on a thread by $s_n\mapsto s_nu_n$. Compatibility gives $p(s_nu_n)=s_{n+1}u_{n+1}$ modulo $p^{n+1}$, and unit multiplication preserves the least occupied position. Consequently the symbolic matrices in line 47 multiply by $(u,s)(v,t)=(uv,sv+t)$, precisely the holomorph law. This uses the action of the unit ring on threads and requires no common ambient ring for the two entries.
