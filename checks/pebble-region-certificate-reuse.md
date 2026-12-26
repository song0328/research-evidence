# Exact deletion and composition certificates for graph-pebbling regions

## Result
Clique boundary and no interior-only delivery suffice to preserve arbitrary exterior reachability and move budgets, with qualified union and serial composition.

## Source and scope
Primary/relevant source: https://digitalcommons.hope.edu/faculty_publications/1486/

Universal scoped equivalence, union/serial closure, public graph exact controls and caching direct tie; no firstness or general speed. This is a scoped research result; historical priority has not been established. Not peer reviewed.

## Proof and reproducible evidence
Label physical tokens, each move consumes two and creates one, no splitting. In any successful sequence each output I→exterior traced backwards inside I has entry ancestor exterior→I, else interior-only delivery. Stopped ancestry trees of distinct outputs have disjoint entries and same connected I component. Replace each matched pair with direct clique move, or omit same endpoint pair; omit unmatched entries. Exterior final balances at least original and move count≤original. Cancel directed cycles (improve balances), then topological execution of acyclic multiset legal since final balance nonnegative. Reverse embedding gives equality. Conversely interior-only exit distinguishes zero exterior. For nonclique boundary nonadjacent endpoints connected by interior path, put one stone at each path interior and two at start; no interior-only first move, but full delivers, deleted graph cannot. Noexit monotone under deletion/count decrease. Union structure for touching/overlap components: if exterior x sees A not B and y sees B not A, u∈A\B adjacent B, clique boundary of B forces u~y contradiction. Union noexit follows deleting I then subset of J inherits noexit. Serial disjoint certificate in G−I preserves all outside-union targets; each I component touches at most one J component due clique boundary, all its other external neighbors are in reduced J boundary, enlarged component has clique boundary. Independent 64 four-vertex graphs ×35 configurations, 73364 union/12112 shortest/44292 serial tests; C5 negative full minimum3 deleted infeasible; lollipop K7+P8 exact 256 exterior queries (100 cost0,18 cost1,138 infeasible), count edit invalidates larger certificate. Prior no-cycle theorem https://milans.us/research/pebbling/complexity/paper.pdf. No general speed or priority.

