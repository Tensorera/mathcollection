# GTM036 · 22C

- **Statement:** [ch05-ex07-problems.tex · 22C](../../../../ConvertedLatex%28EN%29/GTM036/chapters/ch05-ex07-problems.tex)
- **Status:** Solved

For closed inclusions each earlier stage is Fréchet also in the induced topology, so 11.2 gives a topological embedding. Apply 17G to get Hausdorffness, closed stages and completeness.

(a) Each Fréchet stage is barrelled by Baire and bound by 22.3. Apply 19A, then Mackey maximality for barrelled spaces and 20.4.

(b) Proper closed stages have empty interior by absorption. Their countable cover gives meagreness, incompatible with complete metrizability. A countable bounded co-base permits increasing closed bounded disks cofinal by finite hulls and closure. Their spans with gauges are Banach by completeness as in 19A, with continuous inclusions by nesting, and determine the topology by the bound property. Conversely if presented as an increasing Banach limit, each original Fréchet stage maps continuously into some Banach stage. Indeed apply the nonmeagre preimage and closed-graph extension argument of 19B(a) to its inclusion, whose graph is closed in the Hausdorff limit. By 17G every bounded set is bounded inside an original stage, hence inside one Banach stage. Integer multiples of the stage balls thus give a countable co-base. Strong dual metrizability is equivalent by 18.4.

(c) For a decreasing neighborhood base of the reflexive Fréchet space its polars are increasing weak-star compact disks cofinal among strongly bounded sets by barrelledness and 20.4. Their spans with gauges are Banach by the closed-disk argument of 19A since the strong dual is complete by 19C. It is barrelled by reflexivity from 20.7 and bound by 22.16. Hence these disks give an inductive Banach presentation as in (b).

(d) Use the reflexive Banach pair of 20D. The space $G$ there is a reflexive strict countable limit of finite sums with the fixed Fréchet product. Its incomplete Hausdorff quotient cannot be LF, but is generalized LF by taking stage quotients as in 19B. Hence $G$ is not fully complete by 18I, excluding even the subspace case of Krein–Šmulian. Also $G^*$ is reflexive LF by the product and sum description in 20D, while the closed annihilator there is not bound, excluding LF by (a).

(e) Apply 19B in either direction since Fréchet stages are second category by Baire and fully complete by 22.6.

(f) In the Hausdorff setting of 8I take increasing cofinal compact sets by finite unions. Their support stages are closed in the uniform Banach space of bounded continuous functions by vanishing outside a closed set. The inclusions are isometric, so 16C gives LF. For locally compact Hausdorff noncompact $X$ cutoffs at points outside each compact prevent stabilization, so (b) applies after passing to a strict subsequence. Without local compactness the last assertion fails. Take the countable locally convex direct sum of scalar lines. By 17G compact sets are contained in finite stages and bounded there, so integer balls in initial stages are cofinal. No compact set has interior since each lies in a proper subspace. Thus every compactly supported continuous function is zero, giving a metrizable space.

If the opening “topological space” in (f) also drops Hausdorffness from 8I, even the LF assertion can fail. Give the positive integers isolated points and adjoin countably many distinct limit points, each with basic neighborhoods consisting of itself and a cofinite set of integers. All integers together with the first $n$ limit points form compact sets cofinal among compacta, since the set of limit points is closed discrete. A continuous function with infinitely many nonzero integer values has all limit points in its support, precluding compact support. Otherwise continuity forces zero at every added point. Thus every indicated cofinal stage is the same supremum-norm space of finite sequences, which is incomplete and hence not LF.
