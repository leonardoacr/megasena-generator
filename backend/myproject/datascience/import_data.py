import pandas as pd

# Read the Excel file into a pandas DataFrame
# header=None: a primeira linha da planilha também é um sorteio, não um cabeçalho
df = pd.read_excel('assets/megasena.xlsx', engine="openpyxl", header=None)
df2 = pd.read_excel('assets/info.xlsx', engine="openpyxl", header=None)
# Saving the DataFrame to a matrix
past_results = df.to_numpy()

# Convert the DataFrame to a NumPy array
first_position = df.iloc[:, 0].to_numpy()
second_position = df.iloc[:, 1].to_numpy()
third_position = df.iloc[:, 2].to_numpy()
fourth_position = df.iloc[:, 3].to_numpy()
fifth_position = df.iloc[:, 4].to_numpy()
sixth_position = df.iloc[:, 5].to_numpy()

# Convert the info to a list
game_number = [int(n) for n in df2.iloc[:, 0].to_list()]
date = df2.iloc[:, 1].to_list()

# A planilha de resultados tem 1 sorteio a mais que a de datas (o mais recente).
# Completa o início das listas para que o índice seja o mesmo nas duas.
missing = len(past_results) - len(game_number)
if missing > 0:
    game_number = [game_number[0] + missing - i for i in range(missing)] + game_number
    date = [None] * missing + date

inverted_game_number = game_number[::-1]
inverted_date = date[::-1]
