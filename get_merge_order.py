import heapq


def get_merge_order(array):
    heapq.heapify(array)

    total_sum = 0
    steps = []

    print(f"Initial set of cables: {array}")
    print()

    while len(array) > 1:
        first_item = heapq.heappop(array)
        second_item = heapq.heappop(array)

        step_sum = first_item + second_item
        total_sum += step_sum

        steps.append((first_item, second_item, step_sum))

        heapq.heappush(array, step_sum)

        print(f"Merge: {first_item} + {second_item} = {step_sum}")
        print(f"Total cost so far: {total_sum}")

    return total_sum, steps


cables = [11, 15, 3, 1, 20, 8]
total_cost, merge_steps = get_merge_order(cables)

print()
print(f"Minimum total cost: {total_cost}")
