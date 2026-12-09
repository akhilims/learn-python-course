from aiolimiter import AsyncLimiter
gate = AsyncLimiter(2, 1)
print(gate.max_rate, gate.time_period)
