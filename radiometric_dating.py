
import math

def calculate_age_uranium_lead(pb206_238, pb207_235, lambda_238=1.55125e-10, lambda_235=9.8485e-10):
    """
    Calculates the age of a sample using the Uranium-Lead dating method.
    This is a simplified model and assumes concordia.

    Args:
        pb206_238 (float): Ratio of Lead-206 to Uranium-238.
        pb207_235 (float): Ratio of Lead-207 to Uranium-235.
        lambda_238 (float): Decay constant for Uranium-238 (per year).
        lambda_235 (float): Decay constant for Uranium-235 (per year).

    Returns:
        float: Calculated age in years.
    """
    # Simplified calculation, in a real scenario, one would solve for concordia
    # For demonstration, we'll use the U-238 decay series
    if pb206_238 <= 0:
        return 0.0 # Or raise an error for invalid ratio

    age_238 = math.log(1 + pb206_238) / lambda_238
    # In a real application, you'd also calculate age_235 and check for concordance.
    # For this example, we'll just return the U-238 age.
    return age_238

def calculate_age_potassium_argon(ar40_k40, lambda_e=0.581e-10, lambda_b=4.962e-10):
    """
    Calculates the age of a sample using the Potassium-Argon dating method.

    Args:
        ar40_k40 (float): Ratio of Argon-40 to Potassium-40.
        lambda_e (float): Decay constant for electron capture of K-40 (per year).
        lambda_b (float): Decay constant for beta decay of K-40 (per year).

    Returns:
        float: Calculated age in years.
    """
    lambda_total = lambda_e + lambda_b
    if ar40_k40 <= 0:
        return 0.0

    age = (1 / lambda_total) * math.log(1 + (lambda_total / lambda_e) * ar40_k40)
    return age

if __name__ == "__main__":
    # Example for Uranium-Lead dating
    pb206_238_ratio = 0.05
    pb207_235_ratio = 0.004
    u_pb_age = calculate_age_uranium_lead(pb206_238_ratio, pb207_235_ratio)
    print(f"Uranium-Lead Age: {u_pb_age:,.0f} years")

    # Example for Potassium-Argon dating
    ar40_k40_ratio = 0.01
    k_ar_age = calculate_age_potassium_argon(ar40_k40_ratio)
    print(f"Potassium-Argon Age: {k_ar_age:,.0f} years")
