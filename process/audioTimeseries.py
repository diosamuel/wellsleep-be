import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def convert_audio_to_timeseries(audio_path):
    SR_TARGET = 16_000
    y, sr = librosa.load(audio_path, sr=SR_TARGET, mono=True)
    time_axis = np.arange(len(y)) / sr
    df_timeseries = pd.DataFrame({
        "time_s": time_axis,
        "amplitude": y
    })
    return df_timeseries

    interval = 0.1
    df_timeseries["half_sec_bin"] = (df_timeseries["time_s"] // interval).astype(int)

    df_halfsec = (
        df_timeseries
        .groupby("half_sec_bin")
        .agg(
            start_time=("time_s", "min"),
            end_time=("time_s", "max"),
            amplitude_mean=("amplitude", "mean"),
            amplitude_max=("amplitude", "max"),
            amplitude_min=("amplitude", "min"),
            amplitude_rms=("amplitude", lambda x: np.sqrt(np.mean(x**2)))
        )
        .reset_index(drop=True)
    )
    record_start = datetime.utcnow()

    df_halfsec["timestamp_start"] = df_halfsec["start_time"].apply(
        lambda t: record_start + timedelta(seconds=float(t))
    )
    df_halfsec["timestamp_end"] = df_halfsec["end_time"].apply(
        lambda t: record_start + timedelta(seconds=float(t))
    )

    return df_halfsec
