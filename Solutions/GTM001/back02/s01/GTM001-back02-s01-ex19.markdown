# GTM001 · Problem List · (19)

**Status** Solved

**Source** [Problem List (19)](../../../../ConvertedLatex%28EN%29/GTM001/chapters/back02-problem-list.tex#L145)

There is a language distinction here. With the usual arithmetic operations on natural numbers available as terms, the requested separation holds. With only membership and equality and the indicated quantifier domain, it is impossible. Definitions 4.1–2 and 13.9 matter because expanding defined terms can introduce quantifiers.

**Arithmetic reading.** Take the sentence saying that there are reals $E,S$ such that

1. $i\,R\,j$ iff $\langle i,j\rangle_{\mathbb N}\in E$ defines an extensional relation on $\omega$.
2. Every nonempty $X\subseteq\omega$ contains an $R$-minimal member.
3. $S$ is a satisfaction table for $(\omega,R)$ and declares every ZF axiom true.

More explicitly, use the numerical pairing $(i+j)(i+j+1)/2+j$ (clear the denominator in its graph). Quantify numbers over $\mathcal P(\omega)$ with the additional guard $n\in\omega$, since each finite ordinal is a subset of $\omega$. Finite lists can be represented by reals coding graphs on finite initial segments via pairing, or by numbers using the following remainder coding. For a list of length $l$ choose $b$ divisible by $l!$ and larger than all entries. The moduli $1+(i+1)b$ for $i<l$ are pairwise coprime since any common prime divides the index difference and hence $b$. By the Chinese remainder theorem the entries are the corresponding remainders of one number $a$. Code $(l,a,b)$ by iterated pairing. Remainders use only multiplication, addition and order. Thus finite syntax checks, including recognition of axiom instances, can be expressed by asking for a coded finite accepting computation of the syntax checker (initial configuration, local transitions and accepting end, all checked on finite lists).

Require for every formula code and adequate finite assignment that its paired entry belongs to $S$ exactly according to the atomic $R$ and equality tests, Boolean truth tables, and for an existential quantifier, membership of the subformula entry for some replacement of the designated coordinate. For a universal quantifier require membership for every replacement. Use assignments long enough for all variable indices in the formula. Require truth of axioms at every adequate assignment. These are finitely many uniform clauses, and induction on formulas verifies the table. All quantifiers so described have the required guards.

By the proof of 18.1, $M_0=F''\alpha_0$ belongs to $L$ by replacement there. Its satisfaction of ZF is absolute by recursion on standard formulas. Inside $L$ close a countably infinite subset of it under least witnesses in a fixed well-order for all existential formulas, iterating countably often. The union is countable and elementary by induction on formulas. Transport membership to $\omega$ by a bijection and form its satisfaction table in $L$. Foundation gives clause 2. Conversely a witness in $M_0$ would collapse **inside** $M_0$ by well-founded recursion to a transitive set model of ZF. This set is really transitive and satisfies ZF by the same absoluteness. By 18.1 it contains $M_0$, contradicting foundation since it belongs to $M_0$.

**Pure membership reading.** Here is why pairing cannot simply be presumed. Translate into monadic second-order logic of $(\omega,<)$, with set variables for the reals. Translate $X\in Y$ as
$$
\exists n\,[n\in Y\land\forall m\,(m\in X\leftrightarrow m<n)].
$$
Equality is extensional. This works in both transitive models. We show that restricting set quantification to either model gives the same sentence truth as allowing all subsets.

For a finite tuple of unary labels on $\omega$, call it periodic after a prefix if the vector of bits repeats with some positive period from some point on. With such parameters, any true existential set formula in the full structure has a witness periodic after a prefix. Represent any free point parameters by singleton labels and start the periodic tail beyond them (equivalently, bind each point to its unique marked position before measuring depth). To see this, add a witness as one more label and let $r$ be the quantifier depth of the matrix. Color each pair of distinct increasing period boundaries in the tail by the depth-$r$ theory of the intervening half-open labeled block.

There are only finitely many such types. With fixed finitely many named points and labels, depth zero records finitely many atomic facts, and the next type is determined by these facts and the sets of preceding types obtainable by naming one more point or subset. Conversely each type is definable by a finite conjunction of distinguishing formulas, so equal next types allow matching each such choice in either direction. Consequently ordered sums of corresponding finite blocks of equal depth-$r$ types agree to depth $r$. Match each point in its block and each subset block by block, dropping one level each time. Cross-block order is preserved and after $r$ choices all atomic facts agree, which proves the assertion by formula induction (use only point equality, order and label membership as atoms).

Choose infinitely many boundaries homogeneous for this finite coloring. Indeed repeatedly pick the first remaining boundary and thin its infinite tail to one color from that point, then keep a subsequence of picked points with the same chosen color. Keep the prefix before the first such boundary and repeat the block between the first two forever. The old labels are unchanged and the sum argument preserves the matrix. This proves the witness claim.

Every such periodic real belongs to both models by its finite description. More precisely, even for periodic parameters in either model one must also handle nonperiodic witnesses chosen there. The same block argument works **inside** that model for periodic parameters, using its own satisfaction for monadic formulas. The thinning and block matches can be chosen by least finite choices. Thus in each model existential set quantification at periodic parameters reduces to the same periodic candidates. Point quantifiers already have the same domain. Induction on formulas at periodic parameters now gives agreement, starting with the empty tuple. Hence no sentence of the strict pure fragment separates the models. The arithmetic answer uses the wider notation before expansion.
