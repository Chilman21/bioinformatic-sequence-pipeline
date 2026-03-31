def read_fasta(file):
    sequences = {}
    with open (file) as f:
        name = ""
        for line in f:
            line = line.strip()
            if line.startswith(">"):
                name = line[1:]
                sequences[name] = ""
            else:
                sequences[name] += line 
                return sequences
            
def validate_seq(seq):
    return all(base in "ATGC" for base in seq)

def count_nucleotides(seq):
    return {base: seq.count(base) for base in "ATGC"}

def gc_content(seq):
    return round ((seq.count("G") + seq.count("C")) / len(seq) * 100,2)

def reverse_complement(seq):
    mapping = str.maketrans("ATGC", "TAGC")
    return seq.translate(mapping)[::-1] 