There is an Apache-style access log located at `/app/access.log` in the working directory. Analyze the traffic and summarize what you find. Save your findings to a JSON report at `/app/report.json` so they can be reviewed.

Your `/app/report.json` file must meet the following success criteria:
1. It must contain the total number of requests under the key `"total_requests"`.
2. It must contain the count of unique IP addresses under the key `"unique_ips"`.
3. It must contain the most frequently accessed path under the key `"top_path"`.