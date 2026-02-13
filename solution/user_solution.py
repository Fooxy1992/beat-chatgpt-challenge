def solve(input_data: str) -> str:
    """
    Correct solution.

    We maintain:
    - a dict of active deposits by id
    - a running total for O(1) queries

    Cancellations only affect existing active deposits.
    Reusing an ID after cancellation is valid and treated as a new deposit.
    """
    active = {}
    total = 0
    output = []

    for line in input_data.splitlines():
        if not line.strip():
            continue

        parts = line.split()

        if parts[0] == "deposit":
            _, dep_id, amount = parts
            amount = int(amount)

            # If ID already exists, overwrite (edge case explicitly allowed)
            if dep_id in active:
                total -= active[dep_id]

            active[dep_id] = amount
            total += amount

        elif parts[0] == "cancel":
            _, dep_id = parts
            if dep_id in active:
                total -= active[dep_id]
                del active[dep_id]

        elif parts[0] == "query":
            output.append(str(total))

    return "\n".join(output)