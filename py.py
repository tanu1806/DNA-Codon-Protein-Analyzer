

genetic_code = {
    'TTT': 'Phenylalanine (F)', 'TTC': 'Phenylalanine (F)',
    'TTA': 'Leucine (L)', 'TTG': 'Leucine (L)',
    'TCT': 'Serine (S)', 'TCC': 'Serine (S)',
    'TCA': 'Serine (S)', 'TCG': 'Serine (S)',
    'TAT': 'Tyrosine (Y)', 'TAC': 'Tyrosine (Y)',
    'TAA': 'STOP', 'TAG': 'STOP',
    'TGT': 'Cysteine (C)', 'TGC': 'Cysteine (C)',
    'TGA': 'STOP', 'TGG': 'Tryptophan (W)',

    'CTT': 'Leucine (L)', 'CTC': 'Leucine (L)',
    'CTA': 'Leucine (L)', 'CTG': 'Leucine (L)',
    'CCT': 'Proline (P)', 'CCC': 'Proline (P)',
    'CCA': 'Proline (P)', 'CCG': 'Proline (P)',
    'CAT': 'Histidine (H)', 'CAC': 'Histidine (H)',
    'CAA': 'Glutamine (Q)', 'CAG': 'Glutamine (Q)',
    'CGT': 'Arginine (R)', 'CGC': 'Arginine (R)',
    'CGA': 'Arginine (R)', 'CGG': 'Arginine (R)',

    'ATT': 'Isoleucine (I)', 'ATC': 'Isoleucine (I)',
    'ATA': 'Isoleucine (I)', 'ATG': 'Methionine (M)',
    'ACT': 'Threonine (T)', 'ACC': 'Threonine (T)',
    'ACA': 'Threonine (T)', 'ACG': 'Threonine (T)',
    'AAT': 'Asparagine (N)', 'AAC': 'Asparagine (N)',
    'AAA': 'Lysine (K)', 'AAG': 'Lysine (K)',
    'AGT': 'Serine (S)', 'AGC': 'Serine (S)',
    'AGA': 'Arginine (R)', 'AGG': 'Arginine (R)',

    'GTT': 'Valine (V)', 'GTC': 'Valine (V)',
    'GTA': 'Valine (V)', 'GTG': 'Valine (V)',
    'GCT': 'Alanine (A)', 'GCC': 'Alanine (A)',
    'GCA': 'Alanine (A)', 'GCG': 'Alanine (A)',
    'GAT': 'Aspartic acid (D)', 'GAC': 'Aspartic acid (D)',
    'GAA': 'Glutamic acid (E)', 'GAG': 'Glutamic acid (E)',
    'GGT': 'Glycine (G)', 'GGC': 'Glycine (G)',
    'GGA': 'Glycine (G)', 'GGG': 'Glycine (G)'
}

dna = input("Enter DNA sequence: ").upper().replace(" ", "")

if not dna or any(base not in "ATGC" for base in dna):
    print("Invalid DNA sequence!")

else:
    print("\nDNA SEQUENCE:", dna)

    total_codons = 0
    total_amino_acids = 0
    complete_proteins = 0

    print("\n--- CODON ANALYSIS (Reading Frame 1) ---")

    protein_sequence = ""

    for i in range(0, len(dna) - 2, 3):

        codon = dna[i:i+3]
        amino_acid = genetic_code[codon]

        print(codon, "->", amino_acid)

        total_codons += 1

        if amino_acid != "STOP":
            total_amino_acids += 1
            protein_sequence += amino_acid.split("(")[-1][0]

        else:
            if protein_sequence:
                complete_proteins += 1
                print("Protein sequence:", protein_sequence)
                protein_sequence = ""

    if protein_sequence:
        print("Incomplete protein sequence:", protein_sequence)

    print("\n--- FINAL RESULTS ---")
    print("Total codons:", total_codons)
    print("Total amino acids:", total_amino_acids)
    print("Complete protein sequences:", complete_proteins)
    print("Remaining nucleotides:", len(dna) % 3)
