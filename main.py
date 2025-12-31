from faker import Faker
import pandas as pd

fake = Faker()

data = []

for i in range(1,101):
    data.append({
        "order_id":i,
        "customer":fake.name(),
        "city":fake.city(),
        "product":fake.word(),
        "quantity":fake.random_int(1,5),
        "price":fake.random_int(10,100),
        "order_date":fake.date_this_year()
    })

data = pd.DataFrame(data)
# print(data.info(),
#       data.isnull().sum(),
#       data.duplicated().sum())
