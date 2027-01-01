# Theorem 16.51. — Coding a finite vocabulary in a digraph

**Label:** Theorem 16.51.

[Source](../../../../ConvertedLatex%28EN%29/GTM037/chapters/ch16-s16-some-undecidable-theories.tex#L640)

**Status:** Solved

The printed path test permits repeated trips around a cycle. For example a directed 2-cycle also supports a closed walk of length 4. Repair the test by requiring a simple directed cycle of exactly $i+2$ edges through the witness $u$, and simple directed paths of lengths $j+1$ from $u$ to the respective arguments. Require the paths to meet the chosen cycle only at $u$. These are finite first-order conditions using inequalities between the appropriate vertices. The domain is the set of sinks, guarded by its nonemptiness.

For each true tuple of relation $i$, add a fresh directed cycle of length $i+2$ with a distinguished root. From the root add the stipulated outward paths to the tuple entries, with fresh internal vertices. Allow endpoints to coincide. No old vertex emits an edge and every new vertex does. The only simple directed cycles are the added ones, since leaving a cycle leads inevitably to a sink. Only its root can exit a cycle without first following an edge of that cycle. Each outward path ending at a sink has exactly the length assigned to its coordinate. Consequently the decoded tuples are precisely the original ones. For a nullary relation, if present, existence of its cycle alone suffices. Finite structures give finite graphs. The guarded translation preserves validity and lifts finite countermodels, so 16.50 and 15.17 apply.
