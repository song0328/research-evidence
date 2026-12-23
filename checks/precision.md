# Exact intermediate sums for rounded bcsstk01

Download the [Matrix Market file](https://raw.githubusercontent.com/josdejong/mathjs/v15.2.0/tools/matrices/bcsstk01.mtx) and run `python -I precision.py bcsstk01.mtx` beside [the checker](precision.py). The input hash is checked. The checker uses only the standard library on a platform with IEEE binary32 and binary64.

The task is to sum the rows of a symmetric matrix after converting each text value first to binary64 and then to binary32. Arbitrary disjoint groups are allowed within a row. Each group is summed in binary32, then group totals in binary64. Every intermediate sum must be exact for every binary tree inside each stage.

An intermediate node corresponds to a nonempty subset of leaves. Conversely each subset can be grouped as a subtree. Check exact rational sums for all subsets against the two formats. Every subset of every row fits binary64 here. A block is eligible for binary32 precisely when all its subsets fit. The checker propagates failures from subsets to supersets. To minimize the number of blocks it considers each eligible block containing the first remaining term, then solves the smaller complement. Every partition has one such block.

| Quantity | Count |
|---|---:|
| Expanded entries | 400 |
| Rows | 48 |
| Minimum total groups | 222 |
| Binary32 additions within groups | 178 |
| Binary64 additions across groups | 174 |
| All-binary64 baseline | 352 |

This preserves exact sums of the rounded inputs. The total addition count stays 352. The counts exclude planning, conversion and memory costs. They do not establish wall-clock savings or exact sums for the original decimal data.
