# 30.

[Problem List, Section 18](../../../../ConvertedLatex%28EN%29/GTM008/chapters/back02-s18-problem-list-section-18.tex#L5) · [Order topology](../../../../ConvertedLatex%28EN%29/GTM008/chapters/ch01-boolean-algebra.tex#L860)

**Status:** Solved

The stated closure also gives a lower bound for any nonincreasing countable sequence. If eventually constant, take its eventual value. Otherwise extract a cofinal strictly decreasing subsequence and bound it.

Given regular opens $b_{ni}$ for $n<\omega,i<2$, put $U=\bigwedge_n(b_{n0}\vee b_{n1})$ and $W=\bigvee_{f\in2^\omega}\bigwedge_n b_{n,f(n)}$. Always $W\le U$. For $p\in U$, start with $p_0=p$. At step $n$ the union of the two row opens is dense below $p_n$, because $p_n\in U$. Choose $p_{n+1}\le p_n$ in one of them and let $f(n)$ be the chosen bit. These choices can be made recursively using a well-order of $P$ in the usual setting with choice.

A lower bound $q$ of the sequence lies in every chosen open by downward closure. Their intersection is the meet, since an intersection of down-sets is open and regularization stays inside each regular factor. Hence $q\in W$. We have proved every point of $U$ has an extension in $W$. Applying the same argument to every extension of that point shows $U\subseteq\operatorname{int}\overline W=W$. This proves equality.
