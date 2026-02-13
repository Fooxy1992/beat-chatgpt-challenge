def solve(input_data: str) -> str:
    deposits = {}
    cancelled = set()
    total = 0
    result = []

    for line in input_data.splitlines():
        parts = line.split()
        if not parts:
            continue

        if parts[0] == "deposit":
            _, dep_id, amount = parts
            amount = int(amount)
            if dep_id not in cancelled:
                deposits[dep_id] = amount
                total += amount

        elif parts[0] == "cancel":
            _, dep_id = parts
            if dep_id in deposits:
                total -= deposits[dep_id]
                cancelled.add(dep_id)

        elif parts[0] == "query":
            result.append(str(total))

    return "\n".join(result)
