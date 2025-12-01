# neutron_scattering
elastic neutron scattering calculate final energy 
# Elastic Neutron Scattering Energy Calculator

This repository contains a Python program that calculates the final energy of a neutron after it undergoes elastic scattering with a target nucleus of mass number **A**.  
The initial neutron energy is assumed to be **1 MeV**, as required in the assignment.

---

## 📌 Description

When a neutron collides elastically with a target nucleus, its final energy depends on:

- The mass number of the target nucleus (**A**)
- The scattering angle (**θ**) in degrees

The calculation is performed using the standard elastic scattering formula:

\[
E' = E_0 \cdot \left( \frac{A^2 + 1 + 2A\cos\theta}{(A+1)^2} \right)
\]

Where:

- **E₀ = 1 MeV** (initial neutron energy)
- **A** = target mass number
- **θ** = scattering angle (converted to radians)

---

## 📂 File Structure

