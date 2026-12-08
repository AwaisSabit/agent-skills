"""Model the monolith vs microservices trade-off for a concrete
scenario, with numbers the ADR quotes. All inputs are stated
assumptions, not measured facts.
"""

# Stated assumptions for a neighbourhood bakery's online ordering.
ORDERS_PER_DAY = 120
PEAK_REQUESTS_PER_MINUTE = 40
TEAM_SIZE = 2
SERVICES_IF_SPLIT = 4  # ordering, menu, payments, notifications

# Monthly hosting and tooling cost, in PKR, from the provider price
# pages the team checked when the ADR was written.
MONOLITH_HOSTING_PKR = 3_500
MICROSERVICES_HOSTING_PKR = 14_000

# Engineering time spent on deployment and operations, hours per week.
MONOLITH_OPS_HOURS = 2
MICROSERVICES_OPS_HOURS = 10

# If one part fails, how much of the shop stops working?
MONOLITH_BLAST_RADIUS = "whole shop down"
MICROSERVICES_BLAST_RADIUS = "only the failed service down"


def monthly_ops_cost(hours_per_week, hourly_rate_pkr=2_000):
    return hours_per_week * 4 * hourly_rate_pkr


def report():
    print(f"orders per day: {ORDERS_PER_DAY}")
    print(f"peak requests per minute: {PEAK_REQUESTS_PER_MINUTE}")
    print(f"team size: {TEAM_SIZE} developers")
    print()
    print("option              hosting/mo   ops time/wk   ops cost/mo   failure blast radius")
    print(f"monolith            {MONOLITH_HOSTING_PKR:>10,}   {MONOLITH_OPS_HOURS:>11} h   "
          f"{monthly_ops_cost(MONOLITH_OPS_HOURS):>11,}   {MONOLITH_BLAST_RADIUS}")
    print(f"microservices ({SERVICES_IF_SPLIT})   {MICROSERVICES_HOSTING_PKR:>10,}   "
          f"{MICROSERVICES_OPS_HOURS:>11} h   "
          f"{monthly_ops_cost(MICROSERVICES_OPS_HOURS):>11,}   {MICROSERVICES_BLAST_RADIUS}")
    print()
    print(f"microservices cost {MICROSERVICES_HOSTING_PKR // MONOLITH_HOSTING_PKR}x the hosting")
    print(f"and {MICROSERVICES_OPS_HOURS // MONOLITH_OPS_HOURS}x the weekly ops time,")
    print("for a peak load of 40 requests a minute that one small server handles.")


if __name__ == "__main__":
    report()
