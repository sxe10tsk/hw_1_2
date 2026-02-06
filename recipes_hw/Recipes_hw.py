def read_cook_book(filename):
    cook_book = {}

    with open(filename, 'r') as file:
        while True:
            dish_name = file.readline().strip()
            if dish_name == '':
                break

            ingredient_count = int(file.readline().strip())
            ingredients = []

            for i in range(ingredient_count):
                line = file.readline().strip()
                name, quantity, measure = line.split(' | ')
                ingredients.append({
                    'Ингредиент': name,
                    'Количество': int(quantity),
                    'Единица измерения': measure
                })

            cook_book[dish_name] = ingredients
            file.readline()

    return cook_book


def get_shop_list_by_dishes(cook_book, dishes, person_count):

    shopping_list = {}
    for dish in dishes:
        if dish not in cook_book:
            print('Блюда', {dish}, 'нет кулинарной книге')
            continue

        for ingredient in (cook_book.get(dish)):
            position = ingredient['Ингредиент']
            quantity = ingredient['Количество'] * person_count
            measure = ingredient['Единица измерения']

            if position in shopping_list:
                shopping_list[position]['Количество'] += quantity
            else:
                shopping_list[position] = {'Количество' : quantity, 'Единица измерения' : measure}

    return shopping_list


print(get_shop_list_by_dishes(read_cook_book('recipes.txt'), ['Омлет', 'Фахитос'], 3))
