# Build notes for T1B

This task is complete as a starter. Steps to finalize:

1. Ensure `pytest` and `pytest-json-report` are installed.
2. Initialize and tag the starter:
   ```
   cd starter/ && git init && git add . && git commit -m "T1B baseline" && git tag task-baseline
   ```
3. Verify a gold solution (a standard `OrderedDict`-based LRU) passes all hidden tests and the performance test in <2s.
4. The performance test (`test_performance_100k_ops`) makes this task slightly harder than T1A: a naive list-based implementation will pass correctness but fail performance. This is intentional — it tests whether the agent reads the spec carefully.
