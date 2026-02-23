import pandas as pd

def load_data():
    cycles = pd.read_csv("../data/raw/machine_cycles_sample.csv")
    downtime = pd.read_csv("../data/raw/downtime_events_sample.csv")
    scrap = pd.read_csv("../data/raw/scrap_log_sample.csv")
    tools = pd.read_csv("../data/raw/tooling_inventory_sample.csv")
    return cycles, downtime, scrap, tools

def transform(cycles, downtime, scrap, tools):
    cycles["timestamp"] = pd.to_datetime(cycles["timestamp"])
    downtime["start_time"] = pd.to_datetime(downtime["start_time"])
    downtime["end_time"] = pd.to_datetime(downtime["end_time"])
    scrap["timestamp"] = pd.to_datetime(scrap["timestamp"])

    cycles["hour"] = cycles["timestamp"].dt.hour
    cycles["date"] = cycles["timestamp"].dt.date

    return cycles, downtime, scrap, tools

if __name__ == "__main__":
    c, d, s, t = load_data()
    c, d, s, t = transform(c, d, s, t)
    c.to_csv("../data/processed/model_ready_data.csv", index=False)