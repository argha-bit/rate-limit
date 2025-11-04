# Leaky Bucket Algorithm

This folder contains a simple implementation of the Leaky Bucket traffic-shaping algorithm.

Files
- `leaky_bucket.py` — Python implementation of the Leaky Bucket algorithm.
- `dockerfile` — Dockerfile for building a container image that runs the example.

Overview
- The Leaky Bucket algorithm smooths out bursts by processing incoming requests at a fixed outgoing rate.
- Internally it maintains a fixed-capacity queue (the "bucket"). Incoming requests are queued until the bucket is full; when full, further requests are dropped or rejected.

Configuration
- Typical parameters:
  - capacity — maximum number of tokens/requests the bucket can hold.
  - leak_rate — the fixed rate at which the bucket is drained (requests processed) per time unit.

Usage
- Run locally with Python (adjust command line flags if the script implements arguments):
  python leaky_bucket.py

Docker
- Build:
  docker build -t leaky-bucket .
- Run:
  docker run --rm leaky-bucket

Examples
- Send a small burst of requests and observe that the output is emitted at a steady rate defined by `leak_rate` until the bucket is empty.

Complexity
- Time: O(1) per arrival for enqueue/check/drop operations.
- Space: O(capacity).

When to use
- Use Leaky Bucket when you want a fixed, predictable output rate and are willing to drop excess arrivals when capacity is exceeded.

References
- Wikipedia: Leaky Bucket (networking)
- Any standard networking / rate-limiting reference

Notes
- Adjust the README to reflect any command-line flags or I/O specifics of `leaky_bucket.py` if present.
