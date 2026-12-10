def detect_port_drift(baseline: set[int], current: set[int]) -> dict:
    return {"new_ports": sorted(current - baseline), "closed_ports": sorted(baseline - current)}
