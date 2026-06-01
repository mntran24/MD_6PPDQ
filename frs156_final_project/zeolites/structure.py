# xyz_to_lammps.py
# Reads fau_plain.xyz and writes fau.data for LAMMPS/CLAYFF

with open("fau_plain.xyz") as f:
    n = int(f.readline())
    f.readline()  # comment
    atoms = [f.readline().split() for _ in range(n)]

# CLAYFF charges
charges = {"Si": 2.1, "O": -1.05}
type_map = {"Si": 1, "O": 2}

a = 24.345  # cell length in Angstrom

with open("fau.data", "w") as f:
    f.write("FAU zeolite CLAYFF\n\n")
    f.write(f"{n} atoms\n")
    f.write("2 atom types\n\n")
    f.write(f"0.0 {a} xlo xhi\n")
    f.write(f"0.0 {a} ylo yhi\n")
    f.write(f"0.0 {a} zlo zhi\n\n")
    f.write("Masses\n\n")
    f.write("1 28.086  # Si\n")
    f.write("2 15.999  # O\n\n")
    f.write("Atoms  # full\n\n")
    for i, (elem, x, y, z) in enumerate(atoms, 1):
        atype = type_map[elem]
        q = charges[elem]
        # format: atom-id mol-id atom-type charge x y z
        f.write(f"{i} 1 {atype} {q} {x} {y} {z}\n")