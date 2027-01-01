# Section 15 — free-group verification

**Label:** Section 15 — free-group verification

[Source](../../../../ConvertedLatex%28EN%29/GTM047/chapters/ch00-s15-the-group-of-the-complement-of-a-link.tex#L261)

**Status:** Solved

The permitted word operations are reversible. The empty sequence of operations, reversal of a sequence, and concatenation of sequences prove reflexivity, symmetry, and transitivity. Furthermore, an operation on a word can be carried out inside any larger word containing it. Consequently $u\sim u'$ and $v\sim v'$ imply $uv\sim u'v\sim u'v'$. Multiplication of classes is therefore well defined.

Associativity follows from associativity of juxtaposition. The empty word represents a two-sided identity. For $w=a_1^{m_1}\cdots a_k^{m_k}$ put $w^*=a_k^{-m_k}\cdots a_1^{-m_1}$. In $ww^*$ the central pair combines to exponent zero and disappears. Repeating this gives the empty word, and the same argument applies to $w^*w$. Thus every class has a two-sided inverse. Each syllable represents the indicated integral power of the class of its letter, proving the generating assertion.

More generally, evaluating the letters by any function into a group respects each elementary operation by the laws of integral powers. It consequently defines a homomorphism on classes, unique because the letters generate. This also proves the free universal property.
