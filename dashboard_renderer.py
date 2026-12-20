"""
Epidemiological ASCII Dashboard Renderer (v1.2.0)
Project: dengue-amr-outbreak-model
Author: wadiayham12
Description: Connects ClinicalSimulator's climate-driven R0 engine and secondary
             AMR selection pressure model to render seasonal Dhaka risk alerts.
"""

from clinical_simulator import ClinicalSimulator


def estimate_monthly_cases(r0_value, baseline_cases=18000):
    """
    Projects monthly febrile dengue cases from the simulated reproduction rate (R0)
    relative to a pre-monsoon Dhaka baseline.
    """
    return int(round(baseline_cases * (r0_value ** 1.4)))


def render_ascii_dashboard():
    sim = ClinicalSimulator(initial_population=15000000)

    # Seasonal Dhaka monsoon climate vectors: (Month, Temp °C, Rainfall mm, Humidity %)
    seasonal_vectors = [
        ("June", 28.5, 150.0, 74.0),
        ("July", 29.0, 320.0, 82.0),
        ("August", 29.2, 410.0, 84.0),
        ("September", 28.8, 280.0, 79.0),
    ]

    print("=" * 88)
    print("   DHAKA METROPOLITAN EPIDEMIOLOGICAL DATA DASHBOARD (MONSOON ACCELERATION)")
    print("=" * 88)
    print(
        f"{'Month':<11} | {'Climate (T/R/H)':<18} | {'Viral R0':<9} | "
        f"{'Est. Cases':<11} | {'AMR Pressure':<13} | {'Risk Status'}"
    )
    print("-" * 88)

    for month, temp, rain, humidity in seasonal_vectors:
        r0 = sim.calculate_dengue_r0(
            temperature=temp,
            rainfall=rain,
            humidity=humidity,
        )
        projected_cases = estimate_monthly_cases(r0)
        amr_pressure = sim.simulate_amr_selection_pressure(
            dengue_cases=projected_cases
        )
        risk_status = "HIGH SURGE ALERT" if r0 >= 2.0 else "MODERATE WATCH"
        climate_str = f"{temp:.1f}C/{int(rain)}mm/{int(humidity)}%"

        print(
            f"{month:<11} | {climate_str:<18} | {r0:<9.2f} | "
            f"{projected_cases:<11,} | {amr_pressure:<13.6f} | {risk_status}"
        )

    print("=" * 88)


if __name__ == "__main__":
    render_ascii_dashboard()
