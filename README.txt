This repository includes all code to infer all traits discussed in Chapter Five (or the Manuscript for Ca.Hcv.salinus).
Supplementary data is available under: https://zenodo.org/records/24700431


Figures 1 and 2 were generated using the R_script: all_Routput_including_abundance_size.rmd
outside of this most scripts are fairly logical. 

To retrieve homologs a more detailed description is needed.
1. Run BLASTP DIAMOND using a diamond database of salinity_resitance_proteins (available in the supplemenrary Zenodo)
2. Retrieve sequences from BLASTP (this is a very basic script, but not provided). I often just parse the lines in the file and split them using .split('\t')
3. Run FL sequences against the HMMs this is done using HMMalign (run_hmmalign.sh)
4. Then running parse_stockholm.py only the sequences which aligned for more than 70% to the HMM are retrieved. (parse_stockholmy_for_Hmmscan.py)
    You could run a script and use the FL sequences from step 3 to pull them out if they align over 70%.


Coverage was calculated using SAMTools

Get_Ip.py uses a BioPython module to calculate the isoelctric point of the proteomes.
Get_genomes.py retrieves genomes from GTDB
Get_genome_sizes.py parses the GTDB list and retrieves genome sizes (Both Archaea and Bacteria)
make_tsv_protein_passed_hmmalign_hit.py creastes supplementary table 8. 
