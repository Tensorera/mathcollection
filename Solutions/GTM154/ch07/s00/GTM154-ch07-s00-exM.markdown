# GTM154 · Chapter 7 · M.

- **Statement:** [ch04-s07-ex01-problems.tex · M.](../../../../ConvertedLatex%28EN%29/GTM154/chapters/ch04-s07-ex01-problems.tex)
- **Status:** Solved

For two Cantor points sharing exactly $k$ initial ternary digits their distance is at least $3^{-k-1}$ by the separating gap. A Hölder estimate with exponent $b\le1$ and constant $K$ there extends with constant $3K$ to linear gap interpolation. Indeed on one gap of length $l$ a displacement $h$ costs at most $Kl^b h/l\le Kh^b$. Otherwise split at the first and last Cantor points between the inputs and sum at most three bounds.

(i) The binary outputs share $k$ digits so differ by at most $2^{-k}$. With $b=\log 2/\log 3$ this gives $K=2$, hence six suffices.

(ii) Each output coordinate shares at least $\lfloor k/2\rfloor$ binary digits. The Euclidean displacement is at most $\sqrt2\,2^{-\lfloor k/2\rfloor}\le2\cdot2^{-k/2}$. Thus $b=\log 2/(2\log 3)$ works with $K=2\sqrt2$ and global constant $6\sqrt2$. Comparing zero with $3^{-2m}$, whose ternary tail after $2m$ zeros consists of twos, gives displacement $\sqrt2\,2^{-m}$. Any larger exponent makes the ratio unbounded.
