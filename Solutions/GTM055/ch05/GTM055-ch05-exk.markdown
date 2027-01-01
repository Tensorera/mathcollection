# Chapter 5 · K.

**Label:** K.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L182-L196) · [Jordan regions and Proposition 3.12](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex02-problems.tex#L375-L393)

**Status:** Solved

**(i)** For nonempty $K$ and $U\ne\mathbb C$, compactness gives $d=\operatorname{dist}(K,\mathbb C\setminus U)>0$. Choose a grid with $\sqrt2m<d$. For $U=\mathbb C$ use any positive mesh. Let $L$ be the union of **all** closed grid squares meeting $K$. Only finitely many occur by boundedness, and each lies in $U$ because its diameter is $\sqrt2m$. The hint at line 192 starts the union with $Q_7$ rather than $Q_1$, which would omit needed squares. Every $x\in K$ belongs to the interior of the union of the squares incident to it, all of which are selected. Thus $K\subseteq L^\circ$, and $L=\overline{L^\circ}$ since every selected square is the closure of its interior.

By [Problem J](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex05-problems.tex#L173-L177), the boundary has a polygonal formal parametrization $\gamma$ with winding one on $V=L^\circ$ and zero outside $L$. Its range lies in $U\setminus K$ and equals $\partial V$, with $\overline V=L$ compact in $U$. For empty $K$ one may take the empty sum and $V=\varnothing$, or a small closed square inside $U$ if $U$ is nonempty.

**(ii)** At a boundary vertex inspect the four incident squares cyclically. The boundary degree is the number of changes between selected and unselected squares. Degree four occurs exactly when the selected squares are opposite. Such a vertex is outside $K$ because every square incident to a point of $K$ was selected.

Around each of the finitely many degree-four vertices remove a small open axis-parallel square centered there. Choose their closures mutually disjoint, disjoint from $K$, and small enough to encounter no other grid vertex. One can take all half-side lengths to be the same $m/N$ for a sufficiently large integer $N$. The remaining closed set $M$ is therefore a finite union of squares of the finer grid, satisfies $K\subseteq M^\circ$, and lies in $U$. Locally each of the two opposite selected quadrants has had its corner cut away. The four old boundary half-edges now terminate at distinct points and are joined in pairs by the two new corner paths of the cut squares. Every resulting boundary vertex has degree two, including any subdivision vertices on straight edges.

Orient the exposed edges with $M$ on the left. The cancellation construction of Problem J gives one incoming and one outgoing edge at each vertex. Problem I(ii') decomposes them into pairwise disjoint polygonal Jordan loops, with winding one in $M^\circ$ and zero outside $M$. Each component of $M^\circ$ consequently has boundary consisting of some of these finitely many disjoint loops. Indeed each open edge has just one interior side, and at a vertex the retained local sector is connected, so the same interior component runs along an entire boundary loop. Distinct components cannot share a boundary point by this same local description. There are finitely many components because $M$ is a finite union of grid squares. Each is a Jordan domain in the book's sense, which allows several boundary curves, and their closures are pairwise disjoint Jordan regions with union $M$. This also supplies Proposition 3.12.
