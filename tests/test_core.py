from drift_watcher.core import detect_port_drift

def test_port_drift():
    res = detect_port_drift({80, 443}, {80, 443, 8080})
    assert res["new_ports"] == [8080]
    assert res["closed_ports"] == []
