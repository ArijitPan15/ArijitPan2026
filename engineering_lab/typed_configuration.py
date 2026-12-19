"""Build immutable runtime configuration from an explicit environment mapping."""

from dataclasses import dataclass

@dataclass(frozen=True)
class Config:
    port:int
    workers:int

def load_config(env):
    port=int(env.get("PORT","8000"))
    workers=int(env.get("WORKERS","1"))
    if not 1<=port<=65535 or workers<1:
        raise ValueError("invalid configuration")
    return Config(port,workers)


def test():
    assert load_config({})==Config(8000,1)
    assert load_config({"PORT":"9000","WORKERS":"4"})==Config(9000,4)


if __name__ == "__main__":
    test()
