import pandas as pd

def calculate_kpis(cycles, downtime, scrap):
    kpis = {
        "avg_cycle_time": cycles["cycle_time_sec"].mean(),
        "total_scrap": scrap["qty_scrapped"].sum(),
        "downtime_minutes": (pd.to_datetime(downtime["end_time"]) - pd.to_datetime(downtime["start_time"])).dt.total_seconds().sum() / 60
    }
    return pd.DataFrame([kpis])

if __name__ == "__main__":
    cycles = pd.read_csv("../data/processed/model_ready_data.csv")
    downtime = pd.read_csv("../data/raw/downtime_events_sample.csv")
    scrap = pd.read_csv("../data/raw/scrap_log_sample.csv")

    kpis = calculate_kpis(cycles, downtime, scrap)
    kpis.to_csv("../data/processed/kpis.csv", index=False)