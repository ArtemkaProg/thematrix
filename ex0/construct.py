import sys


def is_in_venv():
    return sys.prefix != sys.base_prefix


if not is_in_venv():
    print("python3 -m venv venv_name")
    print("source venv_name/bin/activate")

print(sys.prefix)
print(sys.base_prefix)