import pandas as pd


def compare_kpis(previous, current):
    results = []

    for metric in set(previous) | set(current):
        old_value = previous.get(metric)
        new_value = current.get(metric)

        if old_value is None or new_value is None:
            continue

        try:
            old_value = float(old_value)
            new_value = float(new_value)
        except (TypeError, ValueError):
            continue

        change = new_value - old_value

        change_pct = (
            (change / abs(old_value)) * 100
            if old_value != 0 else None
        )

        results.append({
            "KPI": metric,
            "Previous_Period": old_value,
            "Current_Period": new_value,
            "Absolute_Change": round(change, 2),
            "Percentage_Change": (
                round(change_pct, 2) if change_pct is not None else None
            )
        })

    return pd.DataFrame(results)


def classify_kpi_change(change_pct, higher_is_better=True):
    if change_pct is None:
        return "Insufficient comparison data"

    if change_pct == 0:
        return "No change"

    improvement = (
        change_pct > 0 if higher_is_better else change_pct < 0
    )

    return "Improvement" if improvement else "Decline"
