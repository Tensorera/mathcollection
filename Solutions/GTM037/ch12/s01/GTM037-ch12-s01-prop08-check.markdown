# Proposition 12.8 — Dimension sets

**Label:** Proposition 12.8

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch12-chapter-12-cylindric-algebras.tex#L202)

**Status:** Solved

Recall $i\notin\Delta x$ iff $c_i x=x$.

**(i)** Normality gives $c_i0=0$, while extensivity gives $c_i1=1$.

**(ii)** For $k\notin\{i,j\}$, 12.4(xi) fixes $d_{ij}$ under $c_k$. On the other hand $c_i d_{ij}=c_j d_{ij}=1$ by symmetry and 12.4(x). When $d_{ij}\ne1$ both indicated coordinates therefore occur in its dimension set.

**(iii)** A coordinate fixing both $x$ and $y$ fixes $x+y$ by additivity.

**(iv)** If $c_i x=x$, then $c_i(-x)=c_i(-c_i x)=-c_i x=-x$ by 12.4(viii). Apply the same implication to $-x$ for the converse.

**(v)** Apply (iii) and (iv) to $xy=-(-x+-y)$.

**(vi)** Idempotence removes $i$ from $\Delta c_i x$. If $k$ fixes $x$, then $c_k c_i x=c_i c_k x=c_i x$, proving the remaining inclusion.

**(vii)** For $i\ne j$, apply (vi) to $s_j^i x=c_i(d_{ij}x)$ and use (ii), (v) to obtain $\Delta s_j^i x\subseteq(\Delta x\setminus\{i\})\cup\{j\}$. If $i=j$ the substitution is the identity and the inclusion is automatic.
