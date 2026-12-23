# Counting observations

## QR format

Run [`python -I format_reads.py`](format_reads.py). Use the 32 possible format words for Model 2 and two physical copies of each bit. The format polynomial and mask can be compared with [Nayuki's encoder](https://github.com/nayuki/QR-Code-generator/blob/v1.8.0/java/src/main/java/io/nayuki/qrcodegen/QrCode.java). A read consumes a module. Errors flip any of up to e answers. This model assumes locations are already known.

A fixed selection succeeds iff the restricted minimum distance is at least 2e+1. The checker enumerates coordinates chosen at least once and the subset chosen twice. It rejects a partial choice if even every allowable extra read cannot repair a short distance. Failure at one less than the exhibited length excludes all shorter fixed choices by padding.

For one error the fixed optimum is nine. For two errors it is thirteen. Branching saves one read with two errors. Ask the first nine bit positions, then for each answer string keep every compatible label and its unused error budget. A remaining query must work for both possible answers. The recursive test checks all 512 prefixes and succeeds within three more reads.

For any label, different sets of error times give distinct transcripts even in an adaptive tree padded to fixed depth. With two errors and eleven reads the required 32 × 67 transcripts exceed 2¹¹. With one error and eight reads, 32 × 9 exceeds 2⁸. These bounds give the adaptive optima. The experiment concerns format bits alone.

## UCI tables

Run [`python -I observations.py`](observations.py) online. The input hashes are pinned in the script.

* [Robot Execution Failures](https://archive.ics.uci.edu/dataset/138/robot+execution+failures), LP2. Treat each of 15 time points and six channels as 90 positions. Field 27, then 0 when necessary, costs 52 reads across 47 rows against 94 fixed.
* [Concrete Slump Test](https://archive.ics.uci.edu/dataset/182/concrete+slump+test). Use only the seven ingredient quantities, with a label for recorded slump ≥ 15 cm. Field 5, then 0 when necessary, costs 109 reads across 103 rows against 206 fixed.

Indices start at zero. Each individual column has at least one value shared by rows with different labels. Such rows always need a second read in an exact tree starting there. Enumerating all first columns gives a lower bound on total cost. Each exhibited pair attains it by stopping at every unambiguous row. The script checks every pair as well. Each row has unit weight. These are table lookup costs with the table known in advance. They do not estimate predictive accuracy on future data, acquisition time or operational savings.

## Seoul

Run [`python -I seoul.py`](seoul.py) online. See [GHCN-Daily field definitions](https://www.ncei.noaa.gov/pub/data/ghcn/daily/readme.txt) and the [original study](https://neuron-1a6.pages.dev/results/seoul-dry-spell). The digest covers only the 12 precipitation lines for 1975 joined by LF without a trailing newline. Calendar padding is ignored. The two date substitutions are hypothetical.
