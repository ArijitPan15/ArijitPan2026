"""Adapt an existing provider's response format to a stable internal contract."""

class LegacyProvider:
    def lookup(self,identifier):
        return {"code":identifier,"display_name":"Sample"}

class ProviderAdapter:
    def __init__(self,provider):
        self.provider=provider
    def get(self,identifier):
        record=self.provider.lookup(identifier)
        return {"id":record["code"],"name":record["display_name"]}


def test():
    assert ProviderAdapter(LegacyProvider()).get(5)=={"id":5,"name":"Sample"}


if __name__ == "__main__":
    test()
