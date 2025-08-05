# Завдання: створіть новий локальний репозиторій. Розробіть у ньому простий конвертер валют. Кожну версію та етап розробки конвертеру валют фіксуйте новим коммітом. *Можете додати до конвертера будь який експериментальний функціонал, який треба розробити в окремій гілці experimental. Результатом надішліть ваш репозиторій.
from json import load

def currency():
    with open("./currency.json") as file:
        return load(file)

def converter(cur1: str, cur2: str, val: float):
    data = currency()
    if cur1 not in data or cur2 not in data:
        raise Exception('currency1 or currency2 not finded at programm currecy list.')
    
    return data[cur1] * val * data[cur2]

print( converter("uah", "eur", 50) )