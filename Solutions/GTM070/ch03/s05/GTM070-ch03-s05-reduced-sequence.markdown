# Theorem 5.1. Reduced homology in dimension zero

**Label:** Theorem 5.1. Reduced homology in dimension zero

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch03-s05-the-mayer-vietoris-exact-sequence.tex#L139)

Assume $D=A\cap B\ne\varnothing$ and choose $p\in D$. For each of $D,A,B,X$, augmentation splits $H_0(Y)=\widetilde H_0(Y)\oplus\mathbf Z[p]$. Every inclusion in the diagram preserves the two summands because it preserves augmentation and the chosen point. The connecting image from $H_1(X)$ lies in $\widetilde H_0(D)$, since it is represented by a boundary $\partial a$ of a 1-chain and therefore has coefficient sum zero.

The ordinary Mayer–Vietoris sequence thus splits into the sequence with all degree-zero groups reduced and the elementary exact sequence $0\to\mathbf Z\xrightarrow{t\mapsto(t,t)}\mathbf Z^2\xrightarrow{(r,s)\mapsto r-s}\mathbf Z\to0$. Taking a direct summand of an exact sequence of complexes preserves exactness, as kernels and images split componentwise. Hence the reduced sequence is exact and terminates in $\widetilde H_0(X)\to0$. The reduced maps are canonical restrictions even though the proof used a chosen point.
