# Theorem 14.25 — Spectral representation of least inversion

**Label:** Theorem 14.25 (VI)

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch14-implicit-definability-in-number-theories.tex#L826) · [Comparison clause](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch14-implicit-definability-in-number-theories.tex#L852)

**Status:** Solved

Let $f$ be onto and let $g(x)=\min\{n:f(n)=x\}$. Use the enriched representation $\psi$ of 14.24 in a separate relativized copy. Link its input predicate by a bijection to the global output and its output predicate by a bijection to the global input $X$. For every nongreatest index $b$ of its ordered index set require a comparison graph witnessing a nonsurjective injection in one direction between $X$ and the recorded output fiber $O_b$. This is the intended reading of the damaged comparison clause in the source. It suffices to require the comparison on elements of the ordered index set. If imposed on all other ambient elements as well, their unconstrained output fibers may be chosen of size different from $|X|$ in the existence construction.

Fix $x$ and put $n=g(x)$. Take the finite witness from 14.24 with input size $n$ and output size $f(n)=x$. Use its input as global output and its output as global input, with identity linking maps. For the index with $k<n$ predecessors the recorded output has size $f(k)\ne x$. Between two finite sets of unequal sizes a nonsurjective injection exists from the smaller to the larger. Record one for each such index. This gives the required finite model.

Conversely suppose the global input has finite size $x$, and let $Y$ be the internal input set. If $Y$ were infinite, its ordered index set would be infinite. Starting at the least element and taking $g(x)$ immediate successors gives a nongreatest point with exactly $g(x)$ predecessors. No finite successor stage can be greatest in an infinite order of the stipulated form. By 14.24(iii) this point's output fiber has size $f(g(x))=x$. A nonsurjective injection between finite sets of the same size is impossible, a contradiction. Thus $|Y|=n$ is finite.

Internal spectral correctness and the output link give $f(n)=x$. For every $k<n$ the index with $k$ predecessors is nongreatest, so the comparison forces $f(k)\ne x$. Hence $n=g(x)$ and the global output has size $g(x)$. This proves both spectral requirements and completes the recursion-basis argument.
