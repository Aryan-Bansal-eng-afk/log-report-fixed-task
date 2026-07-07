An Apache-style access log is available at /app/access.log. Create a JSON report at /app/report.json.

The report must be a JSON object with exactly these fields:

1. total_requests: total number of non-empty log lines in /app/access.log.
2. unique_ips: number of distinct client IP addresses. The client IP is the first token on each log line.
3. top_path: the URL path that appears most often inside the quoted HTTP request.

For this access.log, the expected result is:

{
  "total_requests": 6,
  "unique_ips": 3,
  "top_path": "/index.html"
}

Do not save the report anywhere except /app/report.json.