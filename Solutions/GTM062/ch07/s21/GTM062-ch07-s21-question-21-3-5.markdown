# 21.3.5. Question ([25]).

**Label:** 21.3.5. Question ([25]).

[Source](../../../../ConvertedLatex%28EN%29/GTM062/chapters/ch07-s21-ss03-the-embeddability-in-gl-n-z-of-the-holomorph-of-a-polycyclic-group.tex#L118)

**Status:** Partial

**Research question.** The book attributes 21.3.5 to [25], the [*Kourovka Notebook. Unsolved problems in the theory of groups*](../../../../ConvertedLatex%28EN%29/GTM062/chapters/back02-bibliography.tex#L53). The separate 1970 citation supports the known embedding statement. The question asks how the resulting subgroups are situated. The argument below concerns a chosen extension of (6) and leaves the cited research question unresolved.

Here is an explicit description for the natural embedding obtained from the holomorph construction. Let $W=B\operatorname{wr}C$ with base the finitely supported functions $C\to B$, and write $d_b$ for the function supported at the identity with value $b$. Each $\phi\in\operatorname{Aut}B$ acts coordinatewise, fixing $C$, and $b$ acts by conjugation by $d_b$. Together these define $j:\operatorname{Hol}B\to\operatorname{Aut}W$, since $d_b^{\widehat\phi}=d_{b^\phi}$. This map is injective. Indeed, a nonidentity element of $C$ moves the identity coordinate, so commuting with that element forces $d_b=1$ for an element in the kernel. The coordinatewise action then forces $\phi=1$.

For $C=\mathbf Z_2$, identify $d_b$ with $\operatorname{diag}(b,1)$. Applying $\phi$ entrywise and then conjugating by this diagonal matrix gives both formulas (6) of §21.3, including the factors $b^{-1}$ on the left and $b$ on the right in the off-diagonal entries. For general $C$ the construction is uniquely determined by the prescribed images of $B$ and $\operatorname{Aut}B$, which generate the holomorph.

Choose identifications of the normal subgroup with $B$ and of a complement with $A$ as in §6.2. Conjugation gives the right action $b^{\theta(a)}=a^{-1}ba$. Each element has a unique expression $ab$, and $(ab)(a'b')=aa' b^{\theta(a')}b'$. Thus by §6.1(1) the map $ab\mapsto(a,j(\theta(a)b))$ is a homomorphism, injective by its first component and the faithfulness of $j$. For a specified action $\theta:A\to\operatorname{Aut}B$, the corresponding split extension has image

$$E_\theta=\{(a,j(\theta(a)b)):a\in A,\ b\in B\}.$$

Writing $J=j(\operatorname{Hol}B)$ and $D=j(B)$, these are exactly the inverse images in $A\times J$ of graphs of homomorphisms $A\to J/D\cong\operatorname{Aut}B$. Equivalently they contain $1\times D$, project onto $A$, and intersect $1\times J$ in precisely $1\times D$. Distinct actions give distinct images. The intersection of $E_\theta$ and $E_\eta$ lies over the equalizer $\{a:\theta(a)=\eta(a)\}$ with the same kernel $1\times D$. Their conjugates by $1\times j(\operatorname{Aut}B)$ correspond to conjugating the actions in $\operatorname{Aut}B$.

**Conjugacy in the whole direct product.** Put $H=\operatorname{Aut}W$. Then $E_\theta$ and $E_\eta$ are conjugate in $A\times H$ if and only if there is a single $\gamma\in\operatorname{Aut}B$ such that

$$\eta(a)=\gamma^{-1}\theta(a)\gamma\qquad(a\in A).$$

Sufficiency follows above. For necessity, a conjugator $(u,h)$ can be multiplied on the left by the element $(u^{-1},j(\theta(u^{-1})))$ of $E_\theta$, so we may take it to be $(1,k)$. Comparing kernels and then the fibers over each $a$ gives

$$D^k=D,\qquad \widehat{\theta(a)}\,k=k\,\widehat{\eta(a)}\,j(b_a)\quad(b_a\in B).$$

If $B$ is abelian, $D$ is abelian, so $j(b_a)$ acts trivially by conjugation on $D$. Transport the action of $k$ on $D$ to $B$ via $j$ and call it $\gamma$. The displayed identity acting by conjugation on $D$ gives $\theta(a)\gamma=\gamma\eta(a)$.

Suppose $B$ is nonabelian. For $t\in C$ let $D_t$ consist of the inner automorphisms induced by the copy of $B$ at $t$, so $D_1=D$. Each copy maps isomorphically onto $D_t$, since a nonidentity element supported at one coordinate cannot commute with a nontrivial shift. The $D_t$ commute elementwise for distinct indices and are therefore distinct, since each is nonabelian. They are exactly the conjugates of $D$ under $\operatorname{Inn}W$, as the base normalizes each coordinate and the shifts act transitively. Since $k$ normalizes both $D$ and $\operatorname{Inn}W$, it permutes this family fixing $D_1$. Choose $t\ne1$ and write $D_t^k=D_s$, where $s\ne1$. Conjugation by $k$ from $D_t$ to $D_s$ gives an automorphism $\gamma$ of $B$ under the coordinate identifications. Now apply the displayed identity by conjugation to $D_t$. The coordinatewise automorphisms act there and on $D_s$ by their original actions on $B$, and $j(b_a)$ centralizes $D_s$. Again $\theta(a)\gamma=\gamma\eta(a)$, as required.

**Scope.** This classifies the images for the construction extending (6), including their ambient conjugacy. The wording “How are they situated” specifies no particular equivalence relation. Moreover, §21.3 does not state the defining property of the cited unique embedding for general $C$. Even the choice of complement matters for this construction. For example, in $A\times B$ with $A=B=S_3$, the first factor and the diagonal are both complements to $1\times B$. With first projection identifying each complement with $A$, they give respectively the trivial action and the nontrivial conjugation action, hence nonconjugate images by the criterion above. Thus the unmarked extension alone does not determine this image. Whether the cited prescription selects exactly the family described here for arbitrary $C$ remains unverified from the given text.
