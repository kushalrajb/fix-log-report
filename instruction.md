Parse the `access.log` file provided in the current directory and generate a summary JSON report.

Success criteria:
1. The script must produce a file exactly at the absolute path `/app/report.json`.
2. The JSON report must contain a `total_requests` key representing the exact number of log entries.
3. The JSON report must contain a `unique_ips` key representing the exact number of unique IP addresses.
4. The JSON report must contain a `top_path` key representing the most frequently requested path (e.g., `/index.html`).
