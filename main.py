from utils import count_nucleotides, gc_content, read_fasta, reverse_complement, validate_seq
from utlis import * # type: ignore

file = "sequences.fasta"

data = read_fasta(file)

for name , seq in data.items():
    print(f"\nProcessing {name}...")

    if validate_seq(seq):
        print("Valid Sequence")
        print("Length:" , len(seq))
        print("Nucleotide Count;" , count_nucleotides(seq))
        print("GC Content:" , gc_content(seq), "%")
        print("Reverse Complement:",reverse_complement(seq))
    else:
        print("Invalid Sequence")