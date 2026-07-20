There is an Apache-style access log at `/app/access.log`. Parse it and write a small
JSON summary report to `/app/report.json`.

Each non-empty line of the log begins with the client IP address and contains a
quoted request line of the form `"METHOD /path HTTP/1.1"` (for example
`"GET /index.html HTTP/1.1"`).

The report must be a single JSON object with exactly these three keys:

- `total_requests` (integer): the number of non-empty lines in the log.
- `unique_ips` (integer): the number of distinct client IP addresses.
- `top_path` (string): the request path that appears most often.

## Success criteria

1. `/app/report.json` exists and its contents are a single valid JSON object.
2. `total_requests` equals the number of non-empty lines in `/app/access.log`.
3. `unique_ips` equals the number of distinct client IP addresses in the log.
4. `top_path` equals the request path that appears most often in the log.

Example output shape (values illustrative, not the answer):

```json
{"total_requests": 100, "unique_ips": 12, "top_path": "/index.html"}
```
