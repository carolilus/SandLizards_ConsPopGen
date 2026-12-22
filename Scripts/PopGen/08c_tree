#!/bin/bash -l
set -evo pipefail
ml plink
ml bcftools/1.20
module load PDCOLD/23.12
module load iqtree/2.3.5-cpeGNU-23.12

datadir=path/to/in
savedir=path/to/out
scriptsdir=path/to/scripts
CHRMAP=path/to/mapfile # two columns, one with the original chromosome names, one with new names
vcffile=vcffilename
mkdir -p $savedir

bcftools annotate --rename-chrs ${CHRMAP} ${datadir}/${vcffilename}.vcf.gz -Oz -o ${savedir}/${vcffilename}_ren.vcf.gz
plink --vcf ${savedir}/${vcffilename}_ren.vcf.gz --aec --double-id --set-missing-var-ids @:# --make-bed --out ${savedir}/${vcffilename}
plink -bfile ${savedir}/${vcffilename}--aec -indep-pairwise 50 10 0.1 --set-missing-var-ids @:# -out ${savedir}/${vcffilename}_indep
plink -bfile ${savedir}/${vcffilename} --aec  --set-missing-var-ids @:# --make-bed --out ${savedir}/${vcffilename}_pruned -exclude ${savedir}/${vcffilename}_indep.prune.out
wc -l ${savedir}/*.bim ${savedir}/*_pruned.bim
plink -bfile ${savedir}/${vcffilename}_pruned --aec --recode vcf-iid bgz --out ${savedir}/${vcffilename}_final.vcf.gz
python3 ${scriptsdir}/vcf2phylip.py -i ${savedir}/${vcffilename}_final.vcf.gz --output-folder ${savedir}
cd ${savedir}
iqtree2 -s ${vcffilename}_final.min4.phy  -m GTR+ASC -T AUTO --threads-max 8 -st DNA -B 1000 -alrt 1000 -seed 12345 -bnni
iqtree2 -s ${vcffilename}_final.min4.phy.varsites.phy -m GTR+ASC -T AUTO --threads-max 8 -alrt 1000 -st DNA -B 1000 -seed 12345 -bnni
