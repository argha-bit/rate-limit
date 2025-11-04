# Token Bucket Algorithm

This folder contains a simple implementation of the Token Bucket traffic shaping algorithm.

Files
- `token_bucket.py` — Python implementation of the Token Bucket algorithm.
- `dockerfile` — Dockerfile for building a container image that runs the example.

Overview
- The Token Bucket algorithm allows bursts while enforcing a long-term average rate. Tokens are added to the bucket at a fixed rate; each request consumes tokens. If there are enough tokens, the request is allowed; otherwise it is rejected or delayed.

Configuration
- Typical parameters:
  - capacity — maximum number of tokens the bucket can hold.
  - token_rate — the rate at which tokens are added per time unit.

Usage
- Run locally with Python (adjust command line flags if the script implements arguments):
  python token_bucket.py

Docker
- Build:
  docker build -t token-bucket .
- Run:
  docker run --rm token-bucket

Examples
- Generate bursts of requests and observe that short bursts are allowed up to the available tokens, while the long-term rate matches `token_rate`.

Complexity
- Time: O(1) per arrival for token check and consumption.
- Space: O(1).

When to use
- Use Token Bucket when you want to allow bursts up to a limit while enforcing an average rate over time.

References
- Wikipedia: Token Bucket
- Standard networking / rate-limiting references

Notes
- Adjust this README to reflect any command-line flags or behavior implemented in `token_bucket.py`.
