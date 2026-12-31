# GTM036 · 19C

- **Statement:** [ch05-ex04-problems.tex · 19C](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch05-ex04-problems.tex)
- **Status:** Solved

A Cauchy net of functionals converges pointwise to a linear functional because the testing family covers the domain. On each testing set convergence is uniform by passing the scalar Cauchy bounds to the limit. Thus the limit is continuous on every such set and sends every null sequence to zero since the entire sequence including zero is tested. It is bounded on every bounded set, for otherwise choose points $x_n$ there with absolute values of the functional above $n$. Then $x_n/n\to0$, a contradiction. The bound-space hypothesis makes this bounded linear functional continuous by pulling back the scalar unit disk. This proves completeness.

A null sequence with its limit is compact, and multiplying by the closed scalar unit disk preserves compactness. Its closed convex hull is a compact disk by the stated hull property (in the complete case use total boundedness of convex hulls in locally convex spaces and completeness of the closure). Thus compact disks suffice as tests. Pass to finer admissible topologies by 18.3, including Mackey since compact disks are weakly compact and weakly compact disks bounded. In 18F the domain is normed hence bound but the Mackey dual is sequentially incomplete.
