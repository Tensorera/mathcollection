# GTM036 · 22B

- **Statement:** [ch05-ex07-problems.tex · 22B](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch05-ex07-problems.tex)
- **Status:** Solved

(a) Take polars $B_n$ of a decreasing countable closed disk neighborhood base. They increase, cover the dual and contain all equicontinuous sets stagewise. They are compact metrizable by Alaoglu and 17J. Each is a continuous image of the Cantor set. Indeed recursively cover each compact piece by finitely many nonempty compact pieces of diameter below $2^{-k}$ at depth $k$. Encode each child choice surjectively by a finite block of binary digits, using one common length per finite level. Nested pieces give a unique point by compactness, continuously and onto. Binary strings identify with the Cantor set by ternary digits zero and two.

On a Cantor copy in $[2n,2n+1]$ use this surjection and interpolate affinely on each gap. Continuity follows coordinatewise since small gaps have nearby endpoints by uniform continuity, and only finitely many gaps exceed any fixed length. Convexity keeps the range in $B_n$. Join successive intervals linearly and extend constantly to the left. Compact intervals meet only finitely many stages, so the resulting $f$ has the claimed compact-image property. Now $x\mapsto[t\mapsto f(t)(x)]$ is a linear embedding since evaluations separate and uniform convergence on the images of compact sets induces exactly the topology by 17.7.

(b) Use the single weak-star compact metrizable dual unit ball and the same Cantor interpolation on $[0,1]$. The resulting evaluation map preserves the norm by Hahn–Banach.
