from . import main
from . import verify_guesses


def get_results(bandwidth):
    random_play = main.create_random_play(bandwidth)
    result = verify_guesses.verify_guesses(random_play)
    your_game = 'Seu jogo: ' + str([int(n) for n in random_play])
    correct_guesses = 'Você acertou: ' + str(result[0]) + ' números.'
    type_of_prize = 'Prêmio: ' + str(result[4])
    if result[0] >= 4:
        past_result = 'Resultado passado: ' + str([int(n) for n in result[1]])
        game_number = 'Você ganhou um prêmio no jogo de número: ' + \
            str(result[2])
        date = 'Data: ' + str(result[3])
    else:
        past_result = ''
        game_number = ''
        date = ''
        type_of_prize = ''

    return your_game, correct_guesses, past_result, game_number, date, type_of_prize


def get_dashboard_data():
    return main.dashboard_data()


def get_probability_data():
    return main.calculate_probabilities()
