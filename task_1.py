import pulp


model = pulp.LpProblem("Maximize Drinks ", pulp.LpMaximize)


lemonade = pulp.LpVariable("lemonade", lowBound=0, cat="Integer")

fruit_juice = pulp.LpVariable("fruit_juice", lowBound=0, cat="Integer")

model += lemonade + fruit_juice

model += 2 * lemonade + 1 * fruit_juice <= 100, "Water limit"
model += 1 * lemonade <= 50, "Sugar limit"
model += 1 * lemonade <= 30, "Lemon Juice limit"
model += 2 * fruit_juice <= 40, "Fruit Puree limit"

model.solve()

print("Статус:", pulp.LpStatus[model.status])
print("Виробляти лимонаду:", lemonade.varValue)
print("Виробляти фруктового соку:", fruit_juice.varValue)
print("Загальна кількість напоїв:", lemonade.varValue + fruit_juice.varValue)
