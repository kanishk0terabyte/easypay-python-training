

def clean_name(name: str) -> str:
    """Remove extra spaces and convert to Title Case."""
    return " ".join(name.strip().split()).title()


def mask_email(email: str) -> str:
    """Mask email username for privacy (e.g., ka***@company.com)."""
    if "@" not in email:
        raise ValueError("Invalid email address.")
    username, domain = email.split("@", 1)
    visible = username[:2] if len(username) > 2 else username[:1]
    return f"{visible}***@{domain}"


def word_count(text: str) -> int:
    return len(text.split())


if __name__ == "__main__":
    print("direct test of text_ops:")
    print("cleaned:", clean_name("   kanishk   sharma  "))
    print("masked:", mask_email("kanishk@company.com"))