Read the Apache access log located at /app/access.log.

Generate a JSON report and save it to /app/report.json.

Success criteria:

1. Count the total number of requests in the log.
2. Count the number of unique client IP addresses.
3. Determine the most frequently requested path.
4. Write valid JSON to /app/report.json containing exactly these keys:
   - total_requests
   - unique_ips
   - top_path
