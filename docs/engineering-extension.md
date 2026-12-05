# Add dependency ordering and cycle detection with randomized verification

Kahn's algorithm adds dependency ordering and explicit cycle rejection without altering the existing eight algorithms. Seeded DAG tests verify ordering invariants rather than assuming a unique valid answer. Personal exercise: implement a DFS-based alternative, compare memory behavior, and explain why cycles invalidate an execution order.

AI-assisted draft; validation and ownership exercise pending. Run existing unittest discovery. No new empirical results claimed.
