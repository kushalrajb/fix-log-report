import json
import os
import re
from collections import Counter

def get_expected_metrics():
    total = 0
    ips = set()
    paths = Counter()
    
    # Flexibly find the log file
    log_path = "/app/access.log" if os.path.exists("/app/access.log") else "access.log"
    
    with open(log_path, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            ips.add(line.split()[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
                
    return {
        "total_requests": total, 
        "unique_ips": len(ips),
        "top_path": paths.most_common(1)[0][0] if paths else None
    }

def test_all_metrics():
    # 1. Flexibly find the generated report
    report_path = "/app/report.json" if os.path.exists("/app/report.json") else "report.json"
    assert os.path.exists(report_path), f"Expected report.json to exist at {report_path}"
    
    # 2. Get expected values safely inside the test
    expected = get_expected_metrics()
    
    # 3. Load the actual values
    with open(report_path, "r") as f:
        data = json.load(f)
        
    # 4. Compare all keys
    assert "total_requests" in data, "Missing 'total_requests' key"
    assert data["total_requests"] == expected["total_requests"], "total_requests mismatch"
    
    assert "unique_ips" in data, "Missing 'unique_ips' key"
    assert data["unique_ips"] == expected["unique_ips"], "unique_ips mismatch"
    
    assert "top_path" in data, "Missing 'top_path' key"
    assert data["top_path"] == expected["top_path"], "top_path mismatch"
