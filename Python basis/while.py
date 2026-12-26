def run_elevator(requests, start_floor):

    current_floor = start_floor
    floors_traveled = 0

    while requests:

        target = requests.pop(0)

        print("Target floor:", target)

        while current_floor != target:

            if current_floor < target:
                current_floor += 1

            else:
                current_floor -= 1

            floors_traveled += 1

            print("Current floor:", current_floor)

    print("Total floors traveled:", floors_traveled)


run_elevator([3, 7, 2], 1)