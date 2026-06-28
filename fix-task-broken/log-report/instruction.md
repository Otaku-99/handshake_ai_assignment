# Log Report

An Apache-style access log is available at:

    /app/access.log

Generate the file:

    /app/report.json

The output must be valid JSON containing exactly these fields:

- total_requests
- unique_ips
- top_path

Success Criteria

1. `/app/report.json` exists.
2. `/app/report.json` is valid JSON.
3. The JSON contains the keys `total_requests`, `unique_ips`, and `top_path`.
4. The values of those keys are correctly computed from `/app/access.log`.
