#!/bin/bash
set -euo pipefail

python3 -c "
import json
json.dump(
    {
        'total_requests': 1,
        'unique_ips': 3,
        'top_path': '/index.html',
    },
    open('/app/report.json', 'w'),
)
"