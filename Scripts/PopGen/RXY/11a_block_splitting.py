#!/usr/bin/env python3

import math

FAI_PATH = "/cfs/klemming/projects/snic/naiss2024-6-261/Lucia/ref/GCF_009819535.1_rLacAgi1.pri_genomic.fa.fai"
OUTPUT_BED = "100_blocks.bed"
TOTAL_BLOCKS = 100

# Step 1: Read chromosome lengths
chrom_lengths = []
total_length = 0

with open(FAI_PATH) as f:
    for line in f:
        chrom, length, *_ = line.strip().split("\t")
        length = int(length)
        chrom_lengths.append((chrom, length))
        total_length += length
chrom_lengths=chrom_lengths[0:18]

# Step 2: Assign number of blocks per chromosome (initial, fractional)
block_alloc = []
for chrom, length in chrom_lengths:
    frac = max(1, round(length / total_length * TOTAL_BLOCKS))
    block_alloc.append((chrom, length, frac))
print(block_alloc)
# Step 3: Round down, then distribute the remainder
rounded_blocks = [(chrom, length, int(frac)) for chrom, length, frac in block_alloc]
total_assigned = sum(b for _, _, b in rounded_blocks)
remainder = TOTAL_BLOCKS - total_assigned
print(rounded_blocks)
# Distribute remainder to chromosomes with largest fractional remainders
remainders = sorted(
    [(chrom, length, frac - int(frac)) for (chrom, length, frac) in block_alloc],
    key=lambda x: x[2], reverse=True
)

for i in range(remainder):
    chrom_to_update = remainders[i][0]
    for j in range(len(rounded_blocks)):
        if rounded_blocks[j][0] == chrom_to_update:
            rounded_blocks[j] = (rounded_blocks[j][0], rounded_blocks[j][1], rounded_blocks[j][2] + 1)
            break

# Step 4: Write BED file
with open(OUTPUT_BED, "w") as out:
    for chrom, length, num_blocks in rounded_blocks:
        block_size = length // num_blocks
        for i in range(num_blocks):
            start = i * block_size
            end = start + block_size if i < num_blocks - 1 else length
            out.write(f"{chrom}\t{start}\t{end}\n")

print(f"\n Done! BED file with 100 chromosome-respecting blocks written to: {OUTPUT_BED}")