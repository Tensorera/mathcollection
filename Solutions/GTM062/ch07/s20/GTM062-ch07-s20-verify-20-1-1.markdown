# 20.1.1. Theorem (P. Hall).

**Label:** 20.1.1. Theorem (P. Hall).

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch07-s20-ss01-hall-and-carter-subgroups.tex#L6)

**Status:** Solved

Let $\pi$ be the set of prime divisors of $k$, so that $k$ is the full $\pi$-part of $|G|$. We prove existence, conjugacy and containment simultaneously by induction on $|G|$. The cases $G=1$ and $k=1$ are immediate. Choose a minimal nontrivial normal subgroup $A$ of $G$. By Exercise 19.1.7 it is elementary abelian of order $p^m$.

If $p\in\pi$, apply induction in $G/A$ to its full $\pi$-part $k/|A|$. The preimage of a Hall $\pi$-subgroup has order $k$. Every subgroup $B$ of order $k$ contains $A$, since $AB$ is a $\pi$-subgroup containing $B$ and cannot have larger order. Conjugacy therefore lifts from the quotient. For any $\pi$-subgroup $U$, induction puts $UA/A$ in a Hall $\pi$-subgroup of the quotient, whose preimage contains $U$.

Suppose $p\notin\pi$. For existence and conjugacy, let $D$ be the product of all normal $\pi'$-subgroups of $G$. It is itself a normal $\pi'$-subgroup and contains $A$. Choose a minimal nontrivial normal subgroup $H/D$ of $G/D$. Its order is a power of some prime $q\in\pi$, since otherwise $H$ would contradict maximality of $D$. Let $Q$ be a Sylow $q$-subgroup of $H$. Then $H=DQ$. The Frattini argument gives $G=HN_G(Q)=DN_G(Q)$.

If $Q\trianglelefteq G$, quotienting by this nontrivial normal $\pi$-subgroup gives existence and conjugacy exactly as in the first case. Otherwise $N=N_G(Q)$ is proper and has $\pi'$-index in $G$, so induction in $N$ supplies a subgroup of order $k$. For any subgroup $B$ of order $k$, $B\cap H$ has $\pi'$-index in $H$ because $[H:B\cap H]=[HB:B]$ divides $[G:B]$. Since $H=DQ$, this intersection is a Sylow $q$-subgroup of $H$. Conjugate it to $Q$ within $H$. The resulting conjugate of $B$ normalizes $Q$, since $H$ is normal in $G$. Thus every Hall $\pi$-subgroup is conjugate into $N$, where induction gives conjugacy.

Finally let $U$ have order $k'\mid k$. Induction in $G/A$ puts $AU/A$ inside some $C/A$ of order $k$. By the established existence assertion for $C$, choose $B\le C$ of order $k$. Then $AB=C$. The subgroup $E=AU\cap B$ has order $k'$, since $(AU)B=C$ and $|AU|=|A|k'$. Thus $U,E$ are Hall $\pi$-subgroups of $AU$. The established conjugacy assertion gives $U=E^g$ for some $g\in AU$, whence $U\le B^g$. This proves all three assertions.
