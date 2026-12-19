"""Test a service with an injected notification dependency."""

class SignupService:
    def __init__(self,send):
        self.send=send
    def signup(self,email):
        if not email.strip():
            raise ValueError("email required")
        self.send(email,"Welcome")
        return {"email":email}


def test():
    assert (lambda sent: (SignupService(lambda *args: sent.append(args)).signup("a@example.test"),sent))([])==({"email":"a@example.test"},[("a@example.test","Welcome")])


if __name__ == "__main__":
    test()
