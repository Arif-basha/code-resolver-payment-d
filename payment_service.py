SUPPORTED_PAYMENT_CURRENCIES = {
    "USD",
    "EUR",
    "GBP",
    "INR"
}


def process_payment(amount: float, currency: str) -> dict:
    """
    Process a payment after performing basic validation.
    """

    if amount <= 0:
        return {
            "success": False,
            "reason": "Amount must be greater than zero"
        }

    if currency not in SUPPORTED_PAYMENT_CURRENCIES:
        return {
            "success": False,
            "reason": "Unsupported currency"
        }

    fee = amount * 0.02

    return {
        "success": True,
        "amount": amount,
        "currency": currency,
        "fee": fee
    }