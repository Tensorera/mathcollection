# 4.1.1 Introduction

**Label:** 4.1.1 — It is easily checked that all eight vertices become identified with 0

**Status:** Solved

[Source and Figure 152](../../../../ConvertedLatex%28EN%29/GTM072/chapters/ch04-s01-ss01-introduction.tex#L3-L10)

Use $[0,1]^3$, with either endpoint of each coordinate identified while keeping the other coordinates fixed. Every binary coordinate triple is equivalent to $(0,0,0)$ by changing its coordinates successively. At a point of an edge interior the two fixed endpoint coordinates can independently be zero or one. These are exactly the four parallel edge representatives with the same remaining coordinate.

For a coordinate represented by an endpoint use the signed local coordinate $u=x$ near zero and $u=x-1$ near one. For an interior coordinate $x_0$ use $u=x-x_0$ in a small interval avoiding the endpoints. For sufficiently small $\varepsilon>0$ these three coordinates identify the quotient of all corresponding pieces with $(-\varepsilon,\varepsilon)^3$. The inverse uses the ordinary coordinate for nonnegative displacements at a seam and adds one for negative displacements, which is continuous into the quotient because the two limiting endpoints coincide.

Thus eight corner octants form a ball neighbourhood at the identified vertex, four quarters form one along an edge, and two halves form one across a face. Interior points already have ball neighbourhoods. This verifies the manifold assertion.
