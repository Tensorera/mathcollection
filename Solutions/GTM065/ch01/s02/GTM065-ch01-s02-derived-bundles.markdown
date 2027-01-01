# Chapter I, §2 — algebraically derived bundles (a)–(f)

**Label:** Chapter I, §2 — algebraically derived bundles (a)–(f)

**Status:** Solved

[Source](../../../../ConvertedLatex%28EN%29/GTM065/chapters/ch01-s02-vector-bundles.tex#L302)

Use a common trivializing cover. Let $g,h$ change fibre coordinates from chart $\beta$ to chart $\alpha$ for $E,F$ respectively. Applying the given operations to the fibre identifications gives the following changes.

(a) For the sum take $\operatorname{diag}(g,h)$.

(b) On simple tensors use $u\otimes v\mapsto gu\otimes hv$, giving $g\otimes h$.

(c) A matrix $T$ must send $gu$ to $hTu$, so it becomes $hTg^{-1}$.

(d) With scalar target this is the row action $\ell\mapsto\ell g^{-1}$, or $(g^{-1})^t$ on columns.

(e) Apply $g$ to each factor of a wedge, giving $\bigwedge^k g$.

(f) The same rule on symmetric products gives $S^k g$. These last rules descend because tensor powers commute with permutations. All changes preserve composition and identities, hence satisfy the cocycle conditions. Their entries are polynomial in entries of the given matrices and their inverses, so they have the required regularity. Gluing the product charts therefore defines the stated bundles.
