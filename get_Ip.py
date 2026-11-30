from Bio.SeqUtils.ProtParam import ProteinAnalysis as PA
from Bio import SeqIO
iep_list=[]


for record in SeqIO.parse('/home/mad149/Metagenome_grassmere/Halicovarius_salinus_genome/genome/metabat2_isolate_spades_2.11.fa.faa', 'fasta'):
    protein=PA(record.seq)
    iep_list.append(protein.isoelectric_point())

import statistics
average = statistics.mean(iep_list)
median = statistics.median(iep_list)
print('Hcv.salinus',average, median)
iep_list=[]

for record in SeqIO.parse('/home/mad149/Metagenome_grassmere/Halicovarius_salinus_genome/uniparc_proteomecomponent_UP000007954_2026_09_09.fasta', 'fasta'):
    protein=PA(record.seq)
    iep_list.append(protein.isoelectric_point())

import statistics
average = statistics.mean(iep_list)
median = statistics.median(iep_list)
print('Haloquadratum waslbyi', average, median)


iep_list=[]

for record in SeqIO.parse('/home/mad149/Metagenome_grassmere/Halicovarius_salinus_genome/uniprotkb_proteomecomponent_UP000008674_2026_09_09.fasta', 'fasta'):
    protein=PA(record.seq)
    iep_list.append(protein.isoelectric_point())

import statistics
average = statistics.mean(iep_list)
median = statistics.median(iep_list)
print('Salinibacter ruber', average, median)
iep_list=[]


for record in SeqIO.parse('/home/mad149/Metagenome_grassmere/Halicovarius_salinus_genome/uniprotkb_proteome_UP000000625_2026_09_09.fasta', 'fasta'):
    protein=PA(record.seq)
    iep_list.append(protein.isoelectric_point())

import statistics
average = statistics.mean(iep_list)
median = statistics.median(iep_list)
print('Escherichia coli', average, median)


iep_list=[]


for record in SeqIO.parse('/home/mad149/Metagenome_grassmere/Halicovarius_salinus_genome/uniprotkb_proteome_UP000017881_2026_11_29.fasta', 'fasta'):
    protein=PA(record.seq)
    iep_list.append(protein.isoelectric_point())

import statistics
average = statistics.mean(iep_list)
median = statistics.median(iep_list)
print('Spiribacter salinus', average, median)


iep_list=[]


for record in SeqIO.parse('/home/mad149/Metagenome_grassmere/Halicovarius_salinus_genome/uniprotkb_proteomecomponent_UP000008674_2026_09_09.fasta', 'fasta'):
    protein=PA(record.seq)
    iep_list.append(protein.isoelectric_point())

import statistics
average = statistics.mean(iep_list)
median = statistics.median(iep_list)
print('Nanosalina', average, median)

iep_list=[]


for record in SeqIO.parse('/home/mad149/Metagenome_grassmere/Halicovarius_salinus_genome/cleaned/checkm2/protein_files/GCA_964474835.1_SRP090399_co1_21_genomic.faa', 'fasta'):
    protein=PA(record.seq)
    iep_list.append(protein.isoelectric_point())

import statistics
average = statistics.mean(iep_list)
median = statistics.median(iep_list)
print('GB_GCA_964474835.1', average, median)
iep_list=[]

for record in SeqIO.parse('/home/mad149/Metagenome_grassmere/Halicovarius_salinus_genome/cleaned/checkm2/protein_files/GCA_964542585.1_SRP185896_co2_21_genomic.faa', 'fasta'):
    protein=PA(record.seq)
    iep_list.append(protein.isoelectric_point())

import statistics
average = statistics.mean(iep_list)
median = statistics.median(iep_list)
print('GB_GCA_964542585.1', average, median)
iep_list=[]



for record in SeqIO.parse('/home/mad149/Metagenome_grassmere/Halicovarius_salinus_genome/cleaned/checkm2/protein_files/GCA_964561545.1_SRP185896_co2_375_genomic.faa', 'fasta'):
    protein=PA(record.seq)
    iep_list.append(protein.isoelectric_point())

import statistics
average = statistics.mean(iep_list)
median = statistics.median(iep_list)
print('GB_GCA_964561545.1', average, median)

iep_list=[]
for record in SeqIO.parse('/home/mad149/Metagenome_grassmere/Halicovarius_salinus_genome/cleaned/checkm2/protein_files/GCA_964549595.1_SRP185896_co2_326_genomic.faa', 'fasta'):
    protein=PA(record.seq)
    iep_list.append(protein.isoelectric_point())

import statistics
average = statistics.mean(iep_list)
median = statistics.median(iep_list)
print('GB_GCA_964549595.1', average, median)

iep_list=[]
for record in SeqIO.parse('/home/mad149/Metagenome_grassmere/Halicovarius_salinus_genome/cleaned/checkm2/protein_files/GCA_964595485.1_SRP185896_co2_125_genomic.faa', 'fasta'):
    protein=PA(record.seq)
    iep_list.append(protein.isoelectric_point())

import statistics
average = statistics.mean(iep_list)
median = statistics.median(iep_list)
print('GB_GCA_964595485.1', average, median)
