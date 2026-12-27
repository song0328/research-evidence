# Exact cost of anonymous and acquisition-tagged observation with bounded feedback
## Model
There is a finite target class and a finite set of binary-valued questions. A distinguished target x* gives the same bit b to every allowed question. There are n distinct questions q_1,...,q_n such that for each i a target x_i differs from x* on exactly q_i among all allowed questions. The n questions together separate all target classes.

An observation protocol issues a fixed ordered batch of binary questions, receives its response packet, and may choose the next fixed batch from that transcript. Between batches there is a trusted completion boundary; at most r intermediate boundaries are allowed. There is at most one deletion OR insertion of a response record over the entire session. Anonymous responses are ordered within each completed packet, but deletion/insertion can change their alignment. Tagged responses carry the original, trustworthy, expected acquisition identities; an inserted record can conflict with a genuine tag, so a record's payload is not assumed authentic solely because its identifier looks valid. A trusted completion boundary ensures that absent genuine responses cannot arrive later. These are mathematical assumptions, not assertions about field equipment.

Example: all 2^n binary strings with every nonempty OR subset question. Take x* to be the all-ones string and x_i to have a zero at position i only; only singleton query i differs, and singletons distinguish every target. The theorem also applies when only the n+1 distinguished targets are allowed. The exact anonymous law need not apply if a paid constant-zero question is added to the menu, because x* then no longer has a constant answer.

## Theorem
The exact minimum worst-case number of issued observations is
```
anonymous: n + ceil(n/(r+1))
tagged:    2n for r=0, n+1 for r≥1.
```
For r=1 the difference grows as ceil(n/2)−1. Even one intermediate boundary yields n+1 tagged observations, whereas anonymous observations require increasingly many boundaries to approach that value.

## Lower bound for anonymous observations
Follow the protocol on x* with no fault. Every private question q_i must be asked: otherwise x_i follows the same transcript, making the result ambiguous. The no-fault path partitions the first occurrences of the n private questions across at most r+1 batches.

Consider a batch containing d first occurrences of private questions, a of which are asked at least twice in that batch. Let K be the number of prior issued observations, U the number of previously seen distinct private questions, and k the current batch length. Necessarily K≥U and k≥d+a. Consider the possible session in which a response from x* in this batch is deleted. Because all its bits are b, the corrupted packet is the string b repeated k−1 times.

Every private witness x_i whose question appears for the first time once in this batch is consistent with the very same transcript: delete its unique different bit. Every witness whose private question has not yet appeared is also consistent: delete any response in the batch. All these worlds have spent their sole edit. To distinguish x* from each of them along the subsequent x* branch requires the corresponding private questions, irrespective of how the subsequent batches are selected. There are n−U−a such questions. Thus worst-case cost T is at least
```
K + k + (n−U−a) ≥ n+d.
```
For a terminal batch any remaining indistinguishable witness is itself impossibility; the inequality remains valid. Some actual no-fault batch has d≥ceil(n/(r+1)), yielding the lower bound.

## Matching protocol
Partition the n private questions into m=min(n,r+1) nonempty blocks whose maximum size is ceil(n/m). Ask the first m−1 blocks once each. Their completed response lengths reveal whether the sole edit has already taken place. If a length changes in block j, reread that entire block and all remaining blocks once in one final batch; this is fault-free. If no earlier length changes, duplicate each question of the last block consecutively. A doubled binary word has all runs even. A deletion makes exactly one run odd (it cannot erase an entire run), so add one bit to that run. An insertion into a run or at a boundary gives a single odd run, unless an opposite bit splits an even run into two odd pieces; then there are exactly three consecutive odd runs and the middle run has length one. In the one-odd-run case remove one bit from that run (if its length is one, remove the run and merge its equal neighbors). In the three-odd-run case remove the middle singleton and merge its neighbors. These rules reconstruct a unique doubled word; packet length identifies insertion versus deletion. Halving the recovered run lengths reconstructs the original word. The preceding clean blocks and repaired final answers distinguish all targets. The worst cost is n plus the largest block size, matching the lower bound. The argument uses at most m−1 feedback boundaries.

## Tagged case
With one boundary, ask all n private questions with original IDs, and after trusted completion repeat at most one missing or conflicting record using a fresh ID. A missing/conflicting ID means that the sole edit has occurred; identical or foreign inserted records cause no unresolved data. This costs at most n+1. For the lower bound delete a fixed response from the first batch on x*. If a private question is never present in the genuinely received observations, the corresponding witness x_i with the same deletion index follows the same recorded history, including all later adaptive requests. At least n genuine answers must be delivered, so at least n+1 must be issued. Without a feedback boundary, an individual private question must be repeated regardless of the response, since deletion of a sole occurrence would alias x* and x_i. Thus exactly 2n fixed observations suffice in either model.

## Optional boundary cost
Charge λ≥0 per actual intermediate boundary in addition to unit query cost, and allow at most r boundaries. Put m positive first-occurrence batches on the no-fault path, with d_j≥1 and sum d_j=n. The anonymous optimum is exactly
```
n + min_{1 ≤ m ≤ min(n,r+1), sum d_j=n} max_{1 ≤ j ≤ m} [d_j + λ min(j,m−1)].
```
For the same deletion lower-bound branch, a positive batch j<m leaves an unseen question so an additional boundary is necessary to continue; there are at least j boundaries including that one. At the final positive batch there are at least m−1 earlier boundaries. The unequal-block version of the matching protocol realizes these costs on the corresponding edited branches and the clean final branch. This proves the formula. Tagged optimum is min(2n,n+1+λ) when r≥1, and 2n when r=0: if a first-deletion transcript triggers a second batch then at least n+1 queries and a boundary are needed, otherwise every first-deletion history on x* must be settled in the fixed batch so each private query is repeated.

## Independent verification and limits
All binary states and all allowed boundary counts for n=1,...,8 were directly checked against the constructive protocol, with deletion and insertion shadows. A separate direct ordered-batch decision recursion over every nonempty OR mask proved the exact minima for n≤3 and additional private-witness cases n=4,5. These finite replays are controls for the universal proof, not measurements of communication hardware.

Prior work includes standard group testing and feedback/adversary models, e.g. [Klonowski, Kowalski and Pająk (2022)](https://doi.org/10.1016/j.tcs.2022.03.026). This record proves a scoped exact observation tradeoff, not a world-first claim or a general result for arbitrary query types. It does not assert that acquisition tags alone prove a batch is complete; that condition must be independently established.
