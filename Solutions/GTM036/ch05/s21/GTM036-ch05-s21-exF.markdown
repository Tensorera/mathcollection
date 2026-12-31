# GTM036 · 21F

- **Statement:** [ch05-ex06-problems.tex · 21F](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch05-ex06-problems.tex)
- **Status:** Solved

(a) Use completely regular in the Hausdorff sense, necessary for an embedding (two indiscrete points would otherwise fail). Evaluations have norm one by testing the constant one. Their coordinates are continuous and separate points from closed sets by complete regularity, so induce the topology and distinguish points. The closure is compact Hausdorff by weak-star compactness of the dual ball.

(b) At $\phi$ take the value $\phi(f)$, continuous by definition and unique by density.

(c) Composition with $t$ is a contraction from $C(Y)$ into $B(X)$. Its transpose is weak-star continuous by evaluation and takes $e_X(x)$ to $e_Y(t(x))$. The latter evaluation space is compact and closed by compactness of $Y$. Thus the transpose sends the whole closure into it. Compose with inverse evaluation to obtain the extension, unique by density and Hausdorffness.

(d) Multiplicativity is the intersection of zero sets of continuous scalar coordinate differences. A nonzero character sends one to one. Its value at $f$ cannot have modulus above $\|f\|$ since then $f-\phi(f)1$ would have bounded continuous reciprocal yet character zero. Thus the norm is one.

(e) For compact domain the kernel has a common zero. Otherwise finitely many kernel functions are jointly nonvanishing by compactness, and the sum of their squares is an invertible kernel element, impossible. At a common zero apply the kernel condition to $f-\phi(f)1$ to identify evaluation. In general restriction from $C(\beta X)$ to $B(X)$ is an isometric algebra isomorphism by density and (b). Transport the character there and apply the compact case. Conversely evaluations and their limits are multiplicative by (d), as is zero. This proves the identity reading the stray decorations as $H$ and $\beta X$.
