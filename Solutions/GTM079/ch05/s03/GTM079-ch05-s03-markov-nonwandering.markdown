# §5.3 — The non-wandering set of a topological Markov chain

**Label:** §5.3 — The non-wandering set of a topological Markov chain

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM079/chapters/ch05-s04-remarks.tex#L70)

Form the directed graph with edge $i\to j$ when $a_{ij}=1$. For each strongly connected component $C$ containing a directed cycle, let $X_C$ consist of the admissible sequences using only its vertices. Then $\Omega(T)=\bigcup_C X_C$.

If $x$ is non-wandering, fix any finite block of $x$ occupying an interval of length $L$. The cylinder prescribing that block has a return at time $n\ge L$ by Theorem 5.7. A point witnessing the return contains two copies of the block separated by $n$ positions. The intervening path connects the last vertex back to the first. Thus all vertices of the block lie on a common closed walk. Taking intervals containing any two coordinates shows that the entire sequence belongs to one cyclic strongly connected component.

Conversely any finite block in such a component can be completed to a positive-length closed walk by appending a path from its last vertex to its first. For a single vertex use a positive cycle through it. Repeating the walk gives a periodic point in the prescribed cylinder. Every neighborhood of $x\in X_C$ therefore contains a periodic point and returns to itself. The same proof works for the one-sided space using finite initial blocks. The formula also shows $\Omega(T)$ is the closure of the periodic points.
