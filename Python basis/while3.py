def elevator_simulation(floor_requests, initial_floor):
    position = initial_floor
    total_steps = 0

    while floor_requests:
        destination = floor_requests.pop(0)

        if destination == 'stop':
            print('Emergency stop!')
            break

        if destination == position:
            print(f'Already on floor {destination}')
            continue

        while position != destination:
            if position < destination:
                position += 1
            else:
                position -= 1

            total_steps += 1

        print(f'Arrived at floor {position}')

    else:
        print('All requests served')

    return position, total_steps


last_floor, steps_taken = elevator_simulation([3, 3, 7, 2], 1)