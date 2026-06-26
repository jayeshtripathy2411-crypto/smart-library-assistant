import pandas as pd

books = pd.read_csv("books_cover.csv")

query = input("Enter book title: ")

result = books[books["title"].str.contains(query, case=False)]

if len(result) > 0:
    print(result)
else:
    print("Book not found")