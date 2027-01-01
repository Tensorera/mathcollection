# Theorem 5.2.

**Label:** Theorem 5.2.

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM073/chapters/ch02-s01-ss05-the-sylow-theorems.tex#L17-L21)

Let $S$ consist of the $p$-tuples with product $e$. For a representative $0\le k<p$, write $u=a_1\cdots a_k$ and $v=a_{k+1}\cdots a_p$, taking the empty product as $e$. The original product is $uv=e$, hence $v=u^{-1}$ and the rotated product is $vu=e$. Every rotation therefore preserves $S$, even when the group is nonabelian.

Index coordinates cyclically modulo $p$. The rotation $R_k$ has $(R_kx)_i=x_{i+k}$. This depends only on the residue class of $k$. We have $(R_0x)_i=x_i$ and $(R_kR_{k'}x)_i=x_{i+k+k'}=(R_{k+k'}x)_i$. These verify both action axioms.

For completeness, the first $p-1$ entries determine the last, so $|S|=|G|^{p-1}$ is divisible by $p$. The fixed tuples are exactly the constant tuples $(a,\ldots,a)$ with $a^p=e$, since rotation by one generates the acting group. Lemma 5.1 makes their number divisible by $p$. The identity tuple is fixed, so there are at least $p$ fixed tuples and one has $a\ne e$. Its entry has order exactly $p$.
