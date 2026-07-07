def email_validator(email: str) -> bool:
    """Returns wether an email is valid or not.
    Note: Never implement a email validator this way
    use something like RFC 5321 or email-validator package

    Args:
        email (str): The email to validate

    Returns:
        bool: Wether email is valid according it having a '@' and a '.'
    """
    try:
        assert "@" in email and "." in email
        return True
    except AssertionError:
        return False


def event_coder(event_name: str, clients_name: str) -> str:
    client_part = clients_name[0:3].upper()
    event_part = event_name[0:3].upper()
    return event_part + "-" + client_part


def main():
    clients_name = input("Enter clients name: ").title()
    event_name = input(f"What is {clients_name}'s event type: ").title()
    email = input("What is the email address to verify with: ")
    while email_validator(email) is False:
        email = input("Invalid please enter a real email address to verify with: ")
    event_code = event_coder(event_name, clients_name)
    print(f"Event code {event_code}")

    print(f"""
Name:\t\t{clients_name}
Event type:\t{event_name}
Email:\t\t{email}
Event code:\t{event_code}
""")
