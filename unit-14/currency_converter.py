
amount_ngn = float(input("Enter amount in Nigerian naira: "))

# Example exchange rates for practice
ngn_per_usd = 1500.00
ngn_per_gbp = 1900.00

# Convert naira to other currencies
amount_usd = amount_ngn / ngn_per_usd
amount_gbp = amount_ngn / ngn_per_gbp

# Display the results
print(f"Amount in Naira: ₦{amount_ngn:,.2f}")
print(f"Amount in US Dollars: ${amount_usd:,.2f}")
print(f"Amount in British Pounds: £{amount_gbp:,.2f}")

