import logging

logging.basicConfig(
    filename="bot.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def withdraw(amount, balance):
    if amount > balance:
        logging.error("Withdrawal failed: Insufficient funds")
        return balance
    else:
        logging.info(f"Withdrawal successful: {amount}")
        return balance - amount

withdraw(500, 100)
