import pandas as pd, numpy as np, matplotlib.pyplot as plt

def classify_from_rms(e, thr_high, thr_low):
    if e.duration >= 1.0 and e.peak_rms > thr_high:
        return "Snore"
    elif e.duration < 1.0 and e.peak_rms > thr_high:
        return "Cough"
    else:
        return "Background"

def detectCoughSnore(df):
    if "start_time" not in df.columns:
        df["start_time"] = np.arange(len(df)) * 0.5

    assert "amplitude_rms" in df.columns, "Need amplitude_rms column"

    med = df["amplitude_rms"].median()
    mad = np.median(np.abs(df["amplitude_rms"] - med))
    thr_high = med + 2.5 * mad
    thr_low  = med + 1.0 * mad

    df["active"] = df["amplitude_rms"] > thr_low

    events = []
    active = False
    for i, row in df.iterrows():
        if row.active and not active:
            active = True
            start_t = row.start_time
            peak_rms = row.amplitude_rms
        elif row.active and active:
            peak_rms = max(peak_rms, row.amplitude_rms)
        elif not row.active and active:
            end_t = df.loc[i-1, "start_time"] + 0.5
            dur = end_t - start_t
            events.append((start_t, end_t, dur, peak_rms))
            active = False
    if active:
        end_t = df["start_time"].iloc[-1] + 0.5
        dur = end_t - start_t
        events.append((start_t, end_t, dur, peak_rms))

    df_events = pd.DataFrame(events, columns=["start_time","end_time","duration","peak_rms"])
    df_events["label"] = df_events.apply(classify_from_rms, axis=1)
    return df_events