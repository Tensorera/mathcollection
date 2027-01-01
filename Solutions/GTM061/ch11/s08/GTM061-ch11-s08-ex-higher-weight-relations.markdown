# Chapter XI, §8, continuation of the higher-weight relations

**Label:** Chapter XI, §8, continuation of the higher-weight relations

[Source](../../../../ConvertedLatex%28EN%29/GTM061/chapters/ch07-s08-the-hopf-hilton-invariants.tex#L140)

**Status:** Solved

The last paragraph before (8.8) invites a continuation without specifying a stopping weight. We give a finite indexed system $R_k$ for every positive integer $k$, then work out how to generate its equations through weight four using only bracket signs and sphere operations. These are relations forced by symmetry and associativity, with no assertion that they generate all identities of the invariants.

**All weights.** Take $r>0$ as in the sphere decomposition, $\alpha\in\pi_{n+1}(S^{r+1})$, $n<kr$. Fix the orders of §6. Write $U$ for the two-letter basic products of weights $2\le d<k$, $t_w=h_{j-3}(\alpha)$ for $w=w_j$, and $x,y,z$ for ordered wedge inclusions. For a map $T:S^{dr+1}\to\bigvee S^{r+1}$ define the fixed homomorphism
$$C_v(T):\pi_{n+1}(S^{dr+1})\longrightarrow\pi_{n+1}(S^{|v|r+1}),\qquad
C_v(T)=P_v T_*,$$
where $P_v$ is projection under the inverse of (8.2), and $|v|$ denotes weight. Thus these coefficients depend only on the indicated universal maps and dimensions. In particular they can be specified before choosing $\alpha$.

For every two-letter basic $v$ of weight below $k$ impose
$$\sum_{w\in U}\big(C_v(w(x,y))-C_v(w(y,x))\big)t_w=0.$$
For every three-letter alphabet basic $v$ of weight below $k$ impose
$$\sum_{w\in U}\big(C_v(w(x,y))+C_v(w(x+y,z))
-C_v(w(y,z))-C_v(w(x,y+z))\big)t_w=0.$$
Here the second index set includes words using fewer than three letters. Indeed expand the two orders of the sum and the two associations of the triple sum by (8.5), cancel the individual inclusion terms and apply (8.1). The equations are equivalent to these comparisons by uniqueness. All omitted sphere groups vanish by dimension, including when the lists are empty.

One alternative prescription for the coefficients uses only universal bracket coordinates in their **own** dimensions and ordinary Hilton invariants of the inputs. Expand $T$ by biadditivity as a list of bracket monomials $M_1+\cdots+M_s$. Expand $(M_1+\cdots+M_s)\circ t$ by (8.1) applied to the sum of $s$ inclusions composed with $t$, then substitute the $M_i$. For each resulting word $V$ of weight $e$ in the list, take the coordinates of $V(M_i)$ in dimension $edr+1$ by (8.2). To compose this coordinate sum with its coefficient, one may instead use the following terminating recursion. For a single monomial $M$ of weight $D$, write
$$M=\sum_b b\circ c_b,\qquad c_b=P_b(M)\in\pi_{Dr+1}(S^{|b|r+1}),\quad |b|\le D.$$
Apply the same sum-of-inclusions expansion to this sum before composing with its input. Single summands give the coordinates $c_b$ composed with the input directly. Mixed terms have sphere parameter at least $2Dr$ and are themselves universal maps, to which the same coordinate decomposition applies (allow arbitrary maps in place of $M$). Thus this recursion stops by dimension. This prescription uses Hilton projections as universal constants, not a claim to compute arbitrary homotopy groups of spheres.

**Explicit $R_5$.** Put $s=(-1)^{r+1}$, $w=[y,x]$, and denote the coefficients of
$$w,\quad [w,x],\quad [w,y],\quad [[w,x],x],\quad [[w,x],y],\quad [[w,y],y]$$
by $a,b,c,A,B,C$ respectively. Write $S=[\iota_{2r+1},\iota_{2r+1}]$. Interchange gives
$$a=(s\iota)\circ a-s S\circ B,\qquad b=sc,\quad c=sb,\qquad
A=sC,\quad B=-B,\quad C=sA.$$
Indeed for a double bracket $D$ and letters $i,j$, X (7.14) and interchange give
$$[[D,i],j]=-[[i,j],D]-s[[D,j],i].$$
Thus the swapped middle quartic is $-s[w,w]-[[w,x],y]$, and $[w,w]=w\circ S$. Composition on the right by a cubic or quartic coefficient distributes by (8.5), since $n<5r$. For $s=-1$, applying (8.5) to $0=(\iota+(-\iota))\circ a$ gives
$$(-\iota)\circ a=-a+S\circ h_0(a),$$
as triple products already exceed the source dimension.

Here is a coefficient rule for the entire associativity table in this range, avoiding universal projections. Write $D_{ji}=[j,i]$ for $j>i$, order the doubles $D_{yx}<D_{zx}<D_{zy}$, and put
$$F(u,v)=[[ [v,u],u],u]A+[[[v,u],u],v]B+[[[v,u],v],v]C,$$
where juxtaposition with a coefficient means composition. The cubic equations are
$$b+(-1)^r b=c,\qquad c=-b.$$
For each basic quartic take the coefficient of that word in
$$F(x,y)+F(x+y,z)-F(y,z)-F(x,y+z)
+[D_{zy},D_{zx}]h_0(a)-[D_{zx},D_{yx}]h_0(a)$$
and set it equal to zero, using the following explicit linear rules.

* Expand by biadditivity. Terms missing a letter cancel by setting that letter equal to zero. The last two terms come from (8.5) on the sums $D_{zx}+D_{zy}$ and $D_{yx}+D_{zx}$ composed with $a$. Their linear terms cancel. The cubic terms distribute and give the displayed equations by the calculation of (8.7).
* In the remaining left-nested quartics orient the inner pair by interchange. Replace $[D_{zy},x]$ by $-[D_{yx},z]-s[D_{zx},y]$ as in §8. Whenever the last two letters are decreasing use the displayed identity for $[[D,i],j]$. Repeat the triple replacement if necessary. Order brackets of two doubles by antisymmetry.
* Indeed a triple replacement decreases the smaller letter of the inner pair from $y$ to $x$, after which only sorting the last two letters can be needed. Sorting alone leaves the inner pair unchanged. The resulting nested words satisfy exactly the rank conditions of §6. A bracket of equal doubles cannot involve all three letters. Thus no square feeds back into a lower coordinate here.

This supplies every equation by finite additions with specified signs. For example the coefficient of $[[D_{yx},x],z]$ is $sA-B$. The term $[[D_{zy},x],x]A$ gives $-[[D_{yx},z],x]A$ plus a term with inner pair $zx$, so sorting contributes $sA$. The right association contributes $-B$.
