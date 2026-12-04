
#!/usr/bin/env python3

import numpy as np
import matplotlib.pyplot as plt
import re
import sys
import os

# ==========================================
# Input files
# ==========================================

band_file = sys.argv[1] if len(sys.argv) > 1 else 'phosphorene.band.gnu'
scf_file = 'scf.out'

# ==========================================
# Read Fermi energy from SCF output
# ==========================================

if not os.path.isfile(scf_file):
    sys.exit(f"ERROR: {scf_file} not found!")

with open(scf_file, 'r') as f:
    text = f.read()

# Search for Fermi energy
match = re.search(
    r'the Fermi energy is\s+([-+]?\d*\.?\d+)',
    text,
    re.IGNORECASE
)

if match:
    EF = float(match.group(1))
else:
    # Alternative for insulating systems
    match = re.search(
        r' highest occupied level \(ev\):\s*([-+]?\d*\.?\d+)',
        text,
        re.IGNORECASE
    )

    if match:
        EF = float(match.group(1))
    else:
        sys.exit("ERROR: Fermi energy not found in SCF output!")

print(f"Fermi energy = {EF:.6f} eV")

# ==========================================
# Read band structure
# ==========================================

if not os.path.isfile(band_file):
    sys.exit(f"ERROR: {band_file} not found!")

d = np.loadtxt(band_file)

x = np.unique(d[:, 0])

nb = len(d) // len(x)

if len(d) != nb * len(x):
    sys.exit("ERROR: Inconsistent band data!")

e = d[:, 1].reshape(nb, len(x))

# Shift energies relative to Fermi energy
e = e - EF

# ==========================================
# Plot band structure
# ==========================================

plt.figure(figsize=(7, 6))

for b in e:
    plt.plot(x, b, 'r-', lw=1.0)

# High symmetry points
pts = np.linspace(x.min(), x.max(), 5)

for v in pts:
    plt.axvline(v, color='k', lw=0.6, ls='--')

# Fermi level
plt.axhline(0, color='blue', lw=1.0, ls='--',
            label=r'$E_F$')

plt.xticks(pts, [r'$\Gamma$', 'X', 'M', 'Y', r'$\Gamma$'])

plt.ylabel(r'$E-E_F$ (eV)', fontsize=13)
plt.xlabel('Wave vector', fontsize=13)

plt.xlim(x.min(), x.max())
plt.ylim(-5, 5)
plt.grid(axis='y', alpha=0.25)

plt.legend()
plt.tight_layout()

plt.savefig('phosphorene_bands.png', dpi=300)

plt.show()

print("Band structure saved: phosphorene_bands.png"
