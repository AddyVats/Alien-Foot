import random

# Fictional alien genetic bases
bases = "ATGCXYZQLMNP"

# Generate a random alien DNA strand
def generate_alien_dna(length):
    return "".join(random.choice(bases) for _ in range(length))

# Generate three strands
genetic = generate_alien_dna(60)
repair = generate_alien_dna(60)
memory = generate_alien_dna(60)

print("PROJECT GENESIS-9")
print("Fictional Alien Memory DNA\n")

print("Strand Alpha:", genetic)
print("Strand Beta: ", repair)
print("Strand Gamma:", memory)