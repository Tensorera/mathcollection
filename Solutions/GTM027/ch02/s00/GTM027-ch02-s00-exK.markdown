# GTM027 · Chapter 2 · K

- **Statement:** [ch02-ex01-problems.tex, K](../../../../ConvertedLatex%28EN%29/GTM027/chapters/ch02-ex01-problems.tex)
- **Status:** Solved

(a) Expanding idempotence of $r+s$ gives $rs+sr=0$, hence equality.

(b) Let zero act by zero and one by identity. Scalar addition works since doubling vanishes, scalar composition follows immediately and distributivity gives bilinearity.

(c,d) Pointwise operations inherit all Boolean ring identities from $I_2$, with constant one as unit. The bijection $A\mapsto1_A$ carries symmetric difference to addition and intersection to multiplication by the two possible membership values. Thus the set unit is $X$.

(e) Reflexivity follows from idempotence, antisymmetry from commutativity and transitivity from $rs=s,st=t$ implying $rt=rst=t$. The product lies below both factors and fixes any common lower bound by multiplication. The expression $j=r+s+rs$ fixes both factors by multiplication and any common upper bound fixes $j$. Thus these are meet and join, associative by uniqueness of triple bounds. Expanding $r(s+t+st)$ gives $rs+rt+(rs)(rt)$ by idempotence. The dual law follows by expanding $(r\vee s)\wedge(r\vee t)$ with this law and absorbing terms below $r$.

(f) Nonzero maps are onto and have maximal kernel by simplicity of the field. Conversely a maximal quotient is simple and Boolean. For any nonzero $a$ there, $aR'$ in the quotient $R'$ contains $a$ and hence equals $R'$. Thus $a$ acts as identity on every element by idempotence. Uniqueness of identity leaves exactly one nonzero element, giving a unique isomorphism to $I_2$.

(g) The criterion requires nonemptiness, since the empty set satisfies both closure rules vacuously. Ring ideals satisfy them by the join formula and $t=ts$ when $t\le s$. Conversely downward closure supplies zero and products, and $r+s\le r\vee s$ by multiplication, giving addition and hence inverses. Principal segments satisfy the respective rules by extremality of bounds. For the partition map, products map to one precisely when both factors map to one. Two elements of $S$ sum into $S$, mixed sums lie outside by cancellation, and for two in $T$ their sum cannot be in $T$ since its product with their meet is zero. Thus addition is respected.

(h) Extend by 2.I and apply (g). Use $S=\{0\}$ and the upper segment of $r$ to detect $r\ne0$, and apply to differences to distinguish elements.

(i) Clopens contain $X$ and are stable under complement and finite unions and intersections, hence form a unital Boolean subring.

(j) Finite and cofinite sets of integers give a countably infinite Boolean algebra by finite enumeration and complementation. Power sets are finite or uncountable by Cantor's theorem.
