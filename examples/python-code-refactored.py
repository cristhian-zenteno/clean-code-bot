from abc import ABC, abstractmethod
from typing import Optional

class User(ABC):
    """Abstract base class for users."""
    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def handle(self) -> None:
        """Handle the user."""
        pass

    def export_to_xml(self) -> None:
        """Export user data to XML."""
        print(f"Generating XML for {self.name}...")

class Seller(User):
    """Represents a seller user."""
    def __init__(self, name: str):
        super().__init__(name)
        self.commission = 0.10

    def handle(self) -> None:
        """Handle the seller user."""
        print(f"Connecting to database to save {self.name}...")
        print("Calculating sales commission...")

class Buyer(User):
    """Represents a buyer user."""
    def __init__(self, name: str):
        super().__init__(name)
        self.discount = 0.05

    def handle(self) -> None:
        """Handle the buyer user."""
        print(f"Connecting to database to save {self.name}...")
        print("Applying welcome discount...")

class AnonymousUser(User):
    """Represents an anonymous user."""
    def __init__(self):
        super().__init__("Anonymous")

    def handle(self) -> None:
        """Handle the anonymous user."""
        raise ValueError("Anonymous users cannot be processed")

class EmailService:
    """Provides email sending functionality."""
    def send_email(self, message: str) -> None:
        """Send an email with the given message."""
        print(f"Sending email: {message}")

def main() -> None:
    user = Seller("Carlos")
    user.handle()
    user.export_to_xml()
    email_service = EmailService()
    email_service.send_email("Hello, world!")

if __name__ == "__main__":
    main()