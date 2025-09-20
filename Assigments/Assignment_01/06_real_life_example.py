# Q6: Real-Life Example
# The price of one book is 40 rupees.
# ● If you buy 8 books, calculate the total price.
# ● If you have 500 rupees, check (using comparison operator) whether your money is
# enough to buy them or not.
# ● Print the result in a clear message.

# Solution:

book_price: int = 40

number_of_books: int = 8

available_money: int = 500

total_price = book_price * number_of_books

# check karo kya paisay kafi hain ya nahi.
is_money_enough: bool = available_money >= total_price

# this is final result
if is_money_enough:
	print(f"You have enough money to buy {number_of_books} books.")
else:
	print(f"You do not have enough money to buy {number_of_books} books.")

