# Chapter II §9 — Exercise 2. Ideals of the triangular integer ring

**Label:** 2.

[Source, line 16](../../../../ConvertedLatex%28EN%29/GTM030/chapters/ch02-s09-ex02-exercises.tex#L16)

**Status:** Solved

Write $T$ for the ring and identify its elements with triples $(a,b,c)$ representing the upper-left, upper-right and lower-right entries. Multiplication is $(a,b,c)(x,y,z)=(ax,ay+bz,cz)$.

For an ideal $J$ and $X=(a,b,c)\in J$, the products $E_{11}XE_{11}$, $E_{11}XE_{22}$ and $E_{22}XE_{22}$ isolate its three entries and belong to $J$. Thus $J$ is the direct additive sum of its three coordinate subgroups. Each subgroup of $\mathbb Z$ has a unique nonnegative generator, so

$J=J_{r,s,t}=\{(ra,sb,tc):a,b,c\in\mathbb Z\}$

for $r,s,t\ge0$. Multiplying $rE_{11}$ on the right by $E_{12}$ and $tE_{22}$ on the left by $E_{12}$ forces $s\mid r$ and $s\mid t$. Conversely these divisibilities ensure from the multiplication formula that multiplication on either side preserves all three coordinate conditions. They are therefore necessary and sufficient. Here $0\mid u$ means $u=0$.

Every homomorphic image is isomorphic to one of the quotients $T/J_{r,s,t}$, and each quotient occurs. Explicitly its additive group is $\mathbb Z/r\mathbb Z\oplus\mathbb Z/s\mathbb Z\oplus\mathbb Z/t\mathbb Z$, with a zero modulus interpreted as $\mathbb Z$. Multiply representatives by the displayed triple formula and reduce the coordinates modulo $r,s,t$ respectively. The divisibilities ensure the middle coordinate is independent of representatives. This describes all images without asserting that different triples always yield nonisomorphic rings.
