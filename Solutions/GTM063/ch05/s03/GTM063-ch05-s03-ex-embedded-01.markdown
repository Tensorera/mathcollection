# GTM063 · 5.3 · 1. The configurations in Figure V.6

- **Label:** 1. The configurations in Figure V.6
- **Statement:** [Embedded assertion 1 and Figure V.6](../../../../ConvertedLatex%28EN%29/GTM063/chapters/ch05-s03-graphs-on-surfaces.tex#L78) and [reducibility conventions](../../../../ConvertedLatex%28EN%29/GTM063/chapters/ch05-s03-graphs-on-surfaces.tex#L70)
- **Status:** Solved

Use the triangulated minimal-counterexample setting of the source. A separating triangle is impossible, since its two sides could be coloured separately and the three boundary colours matched by a permutation. Similarly a separating quadrilateral is impossible. For the latter, if both opposite pairs have different colours on one side, add either diagonal on the other side, or identify a nonadjacent opposite pair on the first side to obtain an alternative boundary pattern. More directly, each side admits a colouring with either specified diagonal's ends different by adding that diagonal in the empty side. Thus each side admits either a four-distinct pattern or both possible three-colour patterns. A side with a four-distinct pattern also admits a pattern identifying some opposite pair by a Kempe interchange, since the two opposite bichromatic connections cannot cross. This supplies a common pattern unless the two sides each admit only a four-distinct pattern and one different three-colour pattern, in which case they already share the four-distinct pattern. Boundary permutations then glue the colourings. If a diagonal already exists, use that diagonal to split the interface into triangles. In these reductions minimality applies to the smaller planar graphs.

For the degree-four configuration delete its vertex. If its neighbors use fewer than four colours, extend immediately. Otherwise number their colours cyclically $0,1,2,3$. A $0,2$ chain joining the first opposite pair and a $1,3$ chain joining the second would cross. Interchange the two colours on a component of a disconnected pair. Two neighbors now agree and the deleted vertex can be coloured.

Here is a finite boundary-colouring verification for the other two drawings. The second has an inner five-cycle and its central vertex. If the outer pentagon is $b_0,\ldots,b_4$ in cyclic order, inner vertex $i$ sees $b_i,b_{i+1}$, with indices modulo five. In the third drawing label the four inner vertices left, top, right, bottom by $0,1,2,3$. Their edges are $01,12,23,30,13$. The outer ring in cyclic order has six vertices, with inner neighbor lists $501,12,234,45$ respectively, where each digit denotes a ring index. These are obtained by tracing the triangular faces around the configuration. In a triangulation repeated boundary vertices that would pinch this small ring give a separating triangle or quadrilateral, or an extra internal edge creating such a separator. The preceding reductions exclude these. Extra edges outside the ring need not be excluded.

Delete the inner vertices and four-colour the remainder by minimality. Use colours $0,1,2,3$ viewed as two-bit vectors. A boundary word is initially bad if no proper inner colouring extends it. On the pentagon all 240 proper words extend. On the six-ring there are initially 348 bad words. The following exhaustive procedure specifies both the enumeration and the Kempe reductions. It uses only finite loops and can be reproduced directly.

```text
C = {0,1,2,3}
W = all words w in C^n with w[i] != w[(i+1) mod n] for every i
I = all words v in C^h with v[i] != v[j] for each inner edge ij
B = {w in W for which no v in I satisfies
     v[i] != w[j] for every j in the outer neighbor list of i}
repeat:
    D = empty set
    for w in B:
        keep = true
        for a in {1,2,3}:
            possible = false
            for every set partition P of {0,...,n-1}:
                skip P if some block meets both {i:w[i] in {0,a}}
                    and its complement
                skip P if i<j<k<l exist with i,k in one block
                    and j,l in another block
                if for every subfamily Q of P the word obtained by
                    replacing w[i] by w[i] XOR a on the union of Q
                    belongs to B:
                    possible = true
            if not possible: keep = false
        if keep: insert w into D
    if D equals B: stop
    B = D
```

Use $n=5,h=6$ with the five-cycle and five spokes in the second drawing, and $n=6,h=4$ with the listed edges in the third. For the third the successive sizes including the initial set are $348,240,192,96,24,0$. To enumerate partitions without duplication, insert each successive index either as a new singleton or into one existing block.

For correctness, fixing $a$ partitions the four colours into the two pairs interchanged by XOR with $a$. The connected bichromatic components in the exterior induce a partition of the ring respecting those pairs. Distinct components are disjoint, so their ring contacts cannot alternate in the disk exterior to the configuration. This is one of the partitions tested. Swapping colours in any union of its components preserves propriety. If a word was removed in a round, some choice of $a$ guarantees that every possible exterior partition permits a swap into an earlier removed word. Induction on the round therefore yields an extendible colouring. Empty final bad sets establish reducibility for both configurations.
