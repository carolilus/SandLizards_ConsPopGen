#!/bin/bash -l
#### PCA
module load plink
module load bcftools/1.20
datadir=path/to/in
savedir=path/to/out
vcffile=vcffilename
mkdir -p $savedir

bcftools annotate --rename-chrs ${CHRMAP} ${datadir}/${vcffilename}.vcf.gz -Oz -o ${savedir}/${vcffilename}_ren.vcf.gz
plink --vcf ${savedir}/${vcffilename}_ren.vcf.gz --aec --double-id --set-missing-var-ids @:# --make-bed --out ${savedir}/${vcffilename}
plink -bfile ${savedir}/${vcffilename}--aec -indep-pairwise 50 10 0.1 --set-missing-var-ids @:# -out ${savedir}/${vcffilename}_indep
plink -bfile ${savedir}/${vcffilename} --aec  --set-missing-var-ids @:# --make-bed --out ${savedir}/${vcffilename}_pruned -exclude ${savedir}/${vcffilename}_indep.prune.out
plink -bfile ${savedir}/${vcffilename}_pruned --aec  --pca --out ${savedir}/${vcffilename}_pca
date
echo "PCA completed"
