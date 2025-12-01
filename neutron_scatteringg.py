import math

def neutron_scatter_energy(A, theta_deg):
    # Convert angle to radians
    theta = math.radians(theta_deg)

    # Initial neutron energy in MeV
    E0 = 1.0

    # Elastic scattering formula
    numerator = A**2 + 1 + 2 * A * math.cos(theta)
    denominator = (A + 1)**2

    E_prime = E0 * (numerator / denominator)
    return E_prime


def main():
    try:
        A = float(input("Enter target mass number A: "))
        theta_deg = float(input("Enter scattering angle in degrees: "))

        final_energy = neutron_scatter_energy(A, theta_deg)
        print(f"Final neutron energy: {final_energy:.5f} MeV")

    except ValueError:
        print("Invalid input. Please enter numeric values only.")


if _name_ == "_main_":
    main()