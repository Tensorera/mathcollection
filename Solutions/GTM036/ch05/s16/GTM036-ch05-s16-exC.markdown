# GTM036 · 16C

- **Statement:** [ch05-ex01-problems.tex · 16C](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch05-ex01-problems.tex)
- **Status:** Solved

Use all seminorms $p$ on $E$ for which $p\circ f_t$ is continuous at each stage. They give the required topology by 6.6, since every competing continuous seminorm is included.

(a) Restriction to $E_0$ gives precisely the analogous construction since every admissible seminorm extends by projection along $M$. Every seminorm on $M$ extends by the other projection. Subadditivity bounds each original seminorm by the sum of its restrictions on the two components, proving the product description.

(b) A seminorm on the quotient is continuous exactly when its pullback to the sum is continuous, equivalently when its restrictions along the injections are continuous by the locally convex sum definition. This gives precisely the stated topology. Under the cofinal identification of 1I every omitted stage factors through a later retained stage via a continuous transition map, so no tests are lost.

(c) The stated disks have admissible gauges since each pulled-back strict ball contains a positive multiple of the given neighborhood trace. Conversely continuous seminorm balls have those traces. When the images span, each proposed smaller hull absorbs finite sums by normalizing coefficients after scaling each summand into its chosen stage neighborhood. It has the required traces, and choosing each stage neighborhood inside a given trace refines that disk.

(d–f) Test continuity of a linear map by pulling back all target seminorms and use the opening criterion. A quotient uses its single quotient map and a sum its coordinate injections. For spanning images the synthesis map from the sum onto $E$ sends a finite tuple to $\sum f_t(x_t)$. Testing seminorms as in (b) identifies precisely the quotient by its kernel.

(g) Quotient a Banach space such as $\ell^2$ by dense proper finite sequences for a non-Hausdorff example. For incompleteness use 20D(a) with $E=\ell^2$ and $F=c_{00}$ with strongest locally convex topology, complete by 14D and continuously included by 6I. The quotient there is inductive by (e).

(h) Pull the closed graph back under $(u,y)\mapsto(f_tu,y)$. This gives the closed graph of each composite, hence continuity by the stage hypothesis. Apply (d).

(i,j) Compact indices are directed by finite union. Every function belongs to a stage, and equality between representatives is detected on their union, identifying the algebraic limits. Uniform seminorms on larger supports restrict to the original ones since functions, and in the smooth case all derivatives, vanish outside the smaller support. Thus the inclusions are topological embeddings. The trace bases are exactly (c), and (b) allows any cofinal compact family, in particular integer cubes in Euclidean space by boundedness of compact sets.
