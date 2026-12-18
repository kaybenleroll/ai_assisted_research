import random

arrival_rate = 8.0
service_rates = [9.0, 10.0, 12.0]

for service_rate in service_rates:
    utilisation = arrival_rate / service_rate
    wait_minutes = 60 * arrival_rate / (service_rate * (service_rate - arrival_rate))
    print(f"service={service_rate:g}/hour utilisation={utilisation:.3f} wait={wait_minutes:.2f} min")

# Simulate one queue; discard early jobs to reduce empty-start bias.
rng = random.Random(2026)
arrival = 0.0
departure = 0.0
waits = []
for index in range(110_000):
    arrival += rng.expovariate(arrival_rate)
    start = max(arrival, departure)
    departure = start + rng.expovariate(10.0)
    if index >= 10_000:
        waits.append(start - arrival)
print(f"simulated mean wait={60 * sum(waits) / len(waits):.2f} min")
