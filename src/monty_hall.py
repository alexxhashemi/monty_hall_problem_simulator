import random

def monty_hall_game(switch_door):
    doors = ['car', 'goat', 'goat']
    random.shuffle(doors)

    initial_choice = random.choice(range(3))
    # print(f'Initial choice selected: {initial_choice}')

    

    if switch_door:
        doors_revealed = [i for i in range(3) if i != initial_choice and doors[i] != 'car']
        # print(f'Revealed doors are: {doors_revealed}')
        door_revealed = random.choice(doors_revealed)
        # print(f'Revealed door is: {door_revealed}')
        final_choice = [i for i in range(3) if i != initial_choice and i != door_revealed][0]
        # print(f'Switch door is: {final_choice}')
    else:
        final_choice = initial_choice

    return doors[final_choice] == 'car'

def simulate_games(num_game):
    num_game_without_switching = sum(monty_hall_game(False) for _ in range(num_game))
    num_game_with_switching = sum(monty_hall_game(True) for _ in range(num_game))

    return (num_game_without_switching / num_game, num_game_with_switching / num_game)

if __name__ == '__main__':
    num_game = 100000
    win_percentage_without_switching, win_percentage_with_switching = simulate_game(num_game)
    print(f'Win percentage without switching: {win_percentage_without_switching*100}%')
    print(f'Win percentage with switching: {win_percentage_with_switching*100}%')
