# §7.2 — Strict product inequality on noncompact spaces (P. Hulse’s example)

**Label:** §7.2 — Strict product inequality on noncompact spaces (P. Hulse’s example)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch07-s03-remarks.tex#L346-L352)

Here is an explicit realization of the alternating growth described in the source. Partition the nonnegative integers into successive blocks $[N_j,N_{j+1})$, where $N_0=0$, $N_1=2$, and $N_{j+1}=N_j^2$ for $j\ge1$. Assign even blocks to set $A_1$ and odd blocks to $A_2$. Put $b_i(k)=|A_i\cap[0,k)|$ for $k\ge0$ and $b_i(k)=0$ for $k<0$. Then $b_1(k)+b_2(k)=k$ for $k\ge0$, each increment is zero or one, and $\limsup_k b_i(k)/k=1$ for both $i$, by taking endpoints of their respective blocks.

Define $w_i(x)=2^{b_i(\lfloor x\rfloor)}$, $L_i(x)=\int_0^x w_i(t)\,dt$ and $d_i(x,y)=|L_i(x)-L_i(y)|$. Each $L_i$ is an increasing homeomorphism of the real line onto itself, so $d_i$ is a compatible metric. Let $T_i(x)=x+1$. Since $w_i(t)\le w_i(t+1)\le2w_i(t)$, each $T_i$ is Lipschitz with constant two and its inverse is nonexpanding. Distances never decrease under forward translation, so the length-$n$ orbit metric equals the distance after $n-1$ iterates.

On $[0,1]$ this orbit metric is $2^{b_i(n-1)}|x-y|$. For fixed $\varepsilon>0$, the maximum separated cardinality consequently has logarithm $b_i(n-1)\log2+O_\varepsilon(1)$ as $n\to\infty$. On any fixed compact interval $[-M,M]$ with integer $M\ge1$, the orbit metric is bounded above by $2^{b_i(n+M)}|x-y|$. Since $b_i(n+M)\le b_i(n)+M$, the logarithm of its spanning cardinality is at most $b_i(n)\log2+O_{M,\varepsilon}(1)$. These bounds prove $h_{d_i}(T_i)=\log2$ for both factors.

For the product maximum metric, each compact set lies in some $[-M,M]^2$. Products of the preceding spanning sets have logarithmic cardinality at most $(b_1(n)+b_2(n))\log2+O_{M,\varepsilon}(1)=n\log2+O_{M,\varepsilon}(1)$. Conversely products of separated sets in $[0,1]$ are separated in the product, with logarithmic cardinality $(n-1)\log2+O_\varepsilon(1)$. Thus the product entropy equals $\log2<2\log2$. The separate upper limits occur at opposite block endpoints, exactly producing the strict upper-limit inequality in the source.
