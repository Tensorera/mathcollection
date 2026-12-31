# GTM036 · 11J

- **Statement:** [ch03-ex03-problems.tex · 11J](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch03-ex03-problems.tex)
- **Status:** Solved

Take decreasing circled neighborhoods $U_n$ forming a base with $U_{n+1}+U_{n+1}\subset U_n$. Write $D_n=(C\cap U_n)-(C\cap U_n)$. Each is balanced over the reals by convexity of the cone, absorbing by generation, and $D_{n+1}+D_{n+1}\subset D_n$. They give a finer real vector topology by the neighborhood criterion, Hausdorff and metrizable by 6.7. To see completeness take a Cauchy sequence and extract one with successive differences $a_n-b_n$ where $a_n,b_n\in C\cap U_{n+2}$. Each positive series is Cauchy in the original topology by backward addition and converges in $C$ by completeness. The same holds for every tail, whose limit lies in $\overline{U_{n+1}}\subset U_n$ for tails from $n$ by neighborhood shrinking. Thus the difference of the sums plus the initial term is a limit in the finer topology, first for the subsequence and hence for the sequence. Apply 11.4 to the identity onto the original second-category space. Thus the $D_n$ are original neighborhoods.

If the positive linear functional were unbounded on every cone slice, choose $x_n\in C\cap U_{n+2}$ with $f(x_n)>1$. The same summation yields $y\in C$ with every remaining tail in $C$, so $f(y)\ge\sum_{j\le n}f(x_j)>n$ for all $n$. Consequently one slice has bounded values, hence so does its difference neighborhood, proving continuity.
