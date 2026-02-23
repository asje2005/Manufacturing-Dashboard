import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_machine_cycles():
    timestamps = [datetime.now() - timedelta(minutes=i*2) for i in range(200)]
    data = {
        "machine_id": np.random.choice(["M01", "M02", "M03"], 200),
        "timestamp": timestamps,
        "cycle_time_sec": np.random.normal(45, 5, 200).round(),
        "part_number": np.random.choice(["P123", "P456", "P789"], 200),
        "operator": np.random.choice(["OP01", "OP02", "OP03"], 200)
    }
    return pd.DataFrame(data)

if __name__ == "__main__":
    df = generate_machine_cycles()
    df.to_csv("../data/raw/machine_cycles_sample.csv", index=False)