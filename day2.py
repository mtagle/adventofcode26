import utils

waypoint_order = 'roygbv'
waypoint_indexes = {v: k for k, v in dict(list(enumerate(waypoint_order))).items()}
# map of waypoint to its index in the order, ie: r: 0, o: 1... 

def dist_to_next_waypoint(current_color, next_color):
    if current_color == next_color:
        return len(waypoint_order)

    # otherwise... 
    
    s_index = waypoint_indexes[current_color]
    e_index = waypoint_indexes[next_color]

    return (e_index - s_index) % len(waypoint_order)

def program_distance(program):
    current_color = 'r'
    distance_sum = 0
    for next_color in program:
        next_dist = dist_to_next_waypoint(current_color, next_color)
        print(f"distance {next_dist} from {current_color} to {next_color}")
        current_color = next_color
        distance_sum += next_dist
    return distance_sum

def get_best_color(current_color, available_colors):
    if not available_colors:
        # if we don't have any colors availale, there is no best color...
        return None
    # return the best color to choose next
    # we start with the current color, and then go backwards down the waypoint order.
    curr_color_idx = waypoint_indexes[current_color]
    while True:
        curr_best_color = waypoint_order[curr_color_idx]
        if curr_best_color in available_colors:
            return curr_best_color
        curr_color_idx -= 1 % len(waypoint_order)


def maximize_program(program):
    # first thing to do is to get a count of every instruction...
    elem_counts = utils.elem_counts(list(program))
    available_colors = set(elem_counts.keys())

    best_program = ""
    current_color = 'r'
    while available_colors:
        best_color = get_best_color(current_color, available_colors)
        best_program += best_color * elem_counts[best_color]
        available_colors.remove(best_color)
        current_color = best_color

    return best_program

    


def main():
    program = "rvbgrogovrbrgobrgbgrbvvgrovrogrggrrgbvrboborbgggbggrrgroggggobbrvorrborgrrvbgorrgbvggbbggrvvgroorgbbbvbgrrvbgvgrorgggvoggrrobgggbvggrggbvrbgorgrorgrgrrbbrborggrgbogbrgorvogrvobbgbggggbrbrrvbgggggrbovgvgobooovorvgovgrgrroovgrbgvgoovbgvgrrrorboogobgrvrvborrgrbgbvbovvbobvbggbggorbbrrbgbvbbrgooggrvgoobvgbvvgvvrvroobgbgrggvvorbrrogbrorogbgboggbgggrvgggovvbgbvoggvogrrorvbgggrrobrbvbvgrbgggvrrorrgggrrgobgrvrogvrrggrrgrgrbrbvrbbobooogbvbgggvbbggggrroovrbbvgbrgborgrggbrrvggvgbbrbgogbogvgovgrbbrvggogoggrrbgbggbgvvgoorbggbgvgogrbbrgbbbrgobvvbbbbbgrgbgoorobvogvbrrbbrbbrggbrovrvborrbrbroogrrgrgggvggvbgbvovgbbbrbgbrogggbvvrggvrvggbggvbggrbrggbroorbrbgrbrvbgvvggrobgvbrbvggrvgrbbbbgogbgrvoggobrrrgggvvrbbbrbbggrbrboobbbgogbbvrvvbbbrggvgbbbbggbggvvvgroggbvoggbgobrvbrvbgvgrrrgbgobrbgoggrrogvobggogggbrrbrogvoggbrgrvbgororgorrbbogggobggogobgbbggbvgrbgrrrgvbgborbggvrbvbrvrggbgrgobbrbborgbgggggrvbbrbrbggbbgrbobvgrrgrrbbgogvgrbbbobgbvrgvboobrorgvobgbboooggggrgrgr"
    best_program =  maximize_program(program)
    print (best_program)
    print(program_distance(best_program))

if __name__ == "__main__":
    main()


