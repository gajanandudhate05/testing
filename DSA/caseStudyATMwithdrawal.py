class InsufficientBalanceError(Exception):
  """Custom exception for low balance."""

  pass


def atm_withdrawal(balance):
  try:
    amount = float(input("Enter amount to withdraw: ₹"))

    if amount <= 0:
      raise ValueError("Amount must be greater than zero.")
    if amount > balance:
      raise InsufficientBalanceError("Insufficient funds in your account.")

  except ValueError as e:
    print(f"Input Error: {e}")
  except InsufficientBalanceError as e:
    print(f"Transaction Failed: {e}")
  else:
    balance -= amount
    print(f"Withdrawal successful! Remaining balance: ₹{balance:.2f}")
  finally:
    print("Thank you for using our ATM.")


# Driver Code
account_balance = 10000
atm_withdrawal(account_balance)