# Chapter 8 · I.

**Label:** I.

[Source](../../../ConvertedLatex%28EN%29/GTM055/chapters/part01-ex08-problems.tex#L93)

**Status:** Solved

Cover $(a,b)$ by open intervals and take $a<c<d<b$. A finite subcover of $[c,d]$ contains a chain $(u_j,v_j)$ starting at $c$ and reaching $d$, with successive intervals overlapping and right endpoints increasing. Indeed choose a covering interval at $c$ and, until past $d$, choose one covering the current right endpoint. Then $f(u_1+)\le f(c)$, $f(v_k-)\ge f(d)$ and $f(u_{j+1}+)\le f(v_j-)$. Telescoping gives $f(d)-f(c)\le\sum_j[f(v_j-)-f(u_j+)]$, bounded by the full cost. Let $c\downarrow a,d\uparrow b$. Problem D gives the asserted equality on open intervals.

At a continuity point $t$ split each covering interval crossing $t$ into the two open pieces on either side. Their costs add to the original cost. The missing singleton has outer measure zero, by covering it with $(t-h,t+h)$ and letting $h\downarrow0$. Intervals entirely on one side are retained there. Taking infima gives the Carathéodory inequality for $(-\infty,t]$. Continuity points are dense since a monotone function has at most countably many jumps. Intersect rays at continuity points decreasing to any prescribed endpoint to obtain all closed rays. These generate the Borel sets, including all intervals. The restriction satisfies (4), hence is the Stieltjes–Borel measure by A.
