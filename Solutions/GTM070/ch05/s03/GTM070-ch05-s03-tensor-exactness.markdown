# §3. Exactness after tensoring and the splitting criterion

**Label:** §3. Exactness after tensoring and the splitting criterion

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM070/chapters/ch05-s03-definition-and-basic-properties-of-homology-with-arbitrary-coefficients.tex#L20-L46)

For a degreewise short exact sequence $0\to K'\xrightarrow fK\xrightarrow gK''\to0$, right exactness of tensor products gives exactness at the last two terms after tensoring. Injectivity can fail. Use complexes concentrated in degree zero with the sequence $0\to\mathbf Z\xrightarrow{2}\mathbf Z\to\mathbf Z/2\to0$. Tensoring by $\mathbf Z/2$ changes the first map to the zero map on a nonzero group.

For the splitting criterion, suppose $K_n=fK'_n\oplus L_n$. Then $g|_{L_n}$ is injective because its kernel is $L_n\cap fK'_n$, and surjective because $g$ kills the other summand. Its inverse gives $s_n$ with $g_ns_n=1$. Conversely, such a section gives $x=(x-s_ngx)+s_ngx$, where the first term belongs to $\ker g_n=fK'_n$. The intersection of the two summands is zero because applying $g_n$ to $s_ny$ returns $y$. These equivalences hold separately in every degree and impose no differential condition on $s$.
