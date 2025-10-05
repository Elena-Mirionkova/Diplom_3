class Credentials:
    email = "diplomtest07@yandex.ru"
    password = "password"

timeout = 10
types = ['bulka', 'sous', 'filling']

# хэши ингредиентов: булка, соус, начинка
i_hash = {types[0]: '61c0c5a71d1f82001bdaaa6c', types[1]: '61c0c5a71d1f82001bdaaa75', types[2]:'61c0c5a71d1f82001bdaaa70'}

# поведение счетчиков ингредиентов при добавлении в бургер
i_behaviour = {types[0]: ['0', '2', '2'], types[1]: ['0', '1', '2'], types[2]: ['0', '1', '2']}

# счетчики заказов: за все время и за сегодня
order_counters = ['all_time', 'today']
