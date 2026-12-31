# Theorem 30.9 — Reduction of frame validity

**Label:** Theorem 30.9.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch30-s04-theory-of-types.tex#L231)

**Status:** Solved

Use the typed nonemptiness, membership, extensionality and constant-representation axioms described in Lemma 30.8, and fresh typed auxiliary witnesses in the translation. If these axioms entail $\varphi^*$, associate a first-order structure to any frame. It satisfies the axioms by the frame conditions, hence satisfies $\varphi^*$. Lemma 30.7 gives the original sentence in the frame.

Conversely, given a model $B$ of these axioms, let $A=T^o_B$, take $f^o$ to be identity and set

$$f^\tau(y)=\{(f^{\sigma_i}(x_i))_{i\le m}:S^\tau_B(\bar x,y)\}.$$

By induction each lower map is injective, so equality of two images implies equality of their membership sections, and typed extensionality gives equality of the codes. Thus every $f^\tau$ is injective. Take its image as $G^\tau$ and interpret each constant by the image of its representing code. The membership typing axioms and nonemptiness make this a frame. The maps are bijections onto their images preserving and reflecting membership and constant applications. Induction on translated formulas therefore transfers truth from the decoded frame to $B$. Frame validity gives $B\models\varphi^*$.

The printed unguarded version is false. Take a two-element first-order domain $\{a,b\}$, all type predicates equal to $\{a\}$, and every $S^\tau$ containing just the all-$a$ tuple. Each unguarded extensionality axiom holds because the two sections are distinct. Interpret a unary relation constant $R$ by the empty relation, represented by $b$ under the unguarded representation axiom. The frame-valid sentence $\exists P^{(o)}(P=R)$ translates to a false sentence, since only $a$ has the required type and its section is nonempty. This explains the need for typed representatives.
