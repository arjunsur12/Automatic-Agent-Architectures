# Build notes for T1A

This task is essentially complete as a starter. To finish setup:

1. Verify pytest and pytest-json-report are installed in your environment:
   ```
   pip install pytest pytest-json-report
   ```

2. Initialize the starter as a git repo and tag the baseline:
   ```
   cd starter/
   git init
   git add .
   git commit -m "T1A baseline"
   git tag task-baseline
   ```

3. Calibrate difficulty: write a gold solution at `gold/ipv4.py` (don't commit it inside starter/), copy it into `starter/src/` and run the grader. It should pass 100%. Then introduce a broken solution and verify it fails appropriately. The grader is sensitive to:
   - Returning truthy non-bool values (e.g., `1` instead of `True`) — currently NOT distinguished by `is`
   - Raising exceptions instead of returning False

4. Sanity-check the expected pass rate of a baseline (A1) run: 5 manual runs. Aim for the task to land in the discrimination zone (~30-70% pass).
