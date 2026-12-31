# GTM036 · 12G

- **Statement:** [ch03-ex04-problems.tex · 12G](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch03-ex04-problems.tex)
- **Status:** Solved

(a) Continuity at zero gives separate continuity by absorbing each fixed argument into one factor of a controlling rectangle and compensating in the other. The increment is $f(h,y)+f(x,k)+f(h,k)$, proving global continuity. Linear combinations preserve bilinearity and continuity. In seminormed spaces shrink both unit balls by fixed positive factors into a rectangle controlling the output by one. Thus the stated supremum is finite. Normalize each nonzero-seminorm argument to get the product bound, and use arbitrary scaling in a zero-seminorm argument to force zero output seminorm there (first shrink the other argument into its ball). Conversely the bound gives continuity at zero and any nonnegative bound dominates the supremum. Taking suprema gives the seminorm laws, and zero bound forces zero map if the output norm separates.

(b) For fixed $x$, uniform boundedness 12.3 on barrelled $F$ gives equicontinuity of the slices. Thus for any null sequence $y_n$ their values on all $y_n$ are bounded since its range is bounded. Applying 12.3 on barrelled $E$ to $x\mapsto f_\alpha(x,y_n)$ over both indices gives equicontinuity. Hence $f_\alpha(x_n,y_n)$ tends uniformly in $\alpha$ to zero whenever $x_n\to0$. First countability converts this into equicontinuity at zero (otherwise choose violations in successive base members). Fixed-argument slices are equicontinuous in either variable by 12.3, so use the increment formula elsewhere.

(c) For one separately continuous map the values $f(x,y_n)$ are bounded for each fixed $x$ by convergence. The second application of 12.3 in (b) suffices, followed by first countability and (a).

(d) For each closed convex circled zero neighborhood $W$ in $G$, intersect over $x\in A$ the inverse images under the continuous second-variable slices. This closed convex circled set absorbs every point by boundedness of the first-variable images of $A$. By 10.3 it absorbs the sequentially closed, sequentially complete bounded disk $B$. Hence one multiple of $W$ contains every indicated value. Such neighborhoods form a base by local convexity.
