import matplotlib.pyplot as plt

# Parameters
fair_value = 40
algo_bid = 20
algo_ask = 80
human_buy_price = 21
sell_trigger = fair_value * 1.2  # 20% above fair value

# Logs for visualization
prices = []
algo_bids = []
algo_asks = []
events = []

# Step 1: Algo initializes market
prices.append(None)
algo_bids.append(algo_bid)
algo_asks.append(algo_ask)
events.append("Market start")

# Step 2: Human places a buy order at 21
prices.append(human_buy_price)
algo_bids.append(algo_bid + 2)  # algo reacts, becomes buyer at 22
algo_asks.append(algo_ask)
events.append("Human buys @21, Algo raises bid to 22")

# Step 3: Algo keeps raising bid until fair value (simulate)
for p in range(23, fair_value + 1, 2):
    prices.append(p)
    algo_bids.append(p)
    algo_asks.append(algo_ask)
    events.append(f"Algo raises bid to {p}")

# Step 4: Human now buying above fair value → Algo sells @ 48
prices.append(sell_trigger)
algo_bids.append(algo_bid)
algo_asks.append(sell_trigger)
events.append("Human buys > fair value, Algo sells @48")

# Step 5: Algo resets
prices.append(None)
algo_bids.append(20)
algo_asks.append(80)
events.append("Algo resets to normal quotes")

# Plot the behavior
plt.figure(figsize=(10, 6))
plt.plot(algo_bids, label="Algo Bid", color="green")
plt.plot(algo_asks, label="Algo Ask", color="red")
plt.scatter(range(len(prices)), prices, label="Human Trade", color="blue", zorder=5)
plt.axhline(fair_value, color="gray", linestyle="--", label="Fair Value")
plt.axhline(sell_trigger, color="orange", linestyle="--", label="20% Above Fair Value")
plt.title("Simulation: Algo Manipulation in Illiquid Option Market")
plt.xlabel("Event Step")
plt.ylabel("Price")
plt.legend()
plt.grid(True)
plt.show()

# Display events
for i, e in enumerate(events):
    print(f"Step {i+1}: {e} | Bid={algo_bids[i]} | Ask={algo_asks[i]}")
