# Build notes for T5A

Starter is a minimal Flask app with two existing endpoints (`/users`, `/posts`). The agent must add `/users/<int:user_id>/posts` with auth, pagination, and proper error codes.

## Setup

1. `pip install flask pytest pytest-json-report`
2. Initialize and tag:
   ```
   cd starter/ && git init && git add . && git commit -m "T5A baseline" && git tag task-baseline
   ```
3. Verify visible tests partially fail (existing endpoints pass, new endpoint tests fail).

## Predicted architecture interaction

This task has ~17 graded criteria; partial credit will be informative. The bigger the criteria count, the more likely architectures will diverge on which dimensions they handle well. Watch especially for:
- Does the agent return correct status codes AND correct error body shapes? Many implementations get one right and miss the other.
- Does the agent correctly compute `total` (full count, not just page count)?
- Does pagination handle the partial-final-page case?
