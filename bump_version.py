import re, pathlib

setup_file = pathlib.Path("setup.py")
content = setup_file.read_text()

match = re.search(r'VERSION = "(\d+)\.(\d+)\.(\d+)"', content)
if not match:
    raise SystemExit("VERSION not found in setup.py")

major, minor, patch = map(int, match.groups())

# bump logic
patch += 1
if patch >= 100:   # rollover patch
    patch = 0
    minor += 1

if minor >= 10:    # rollover minor
    minor = 0
    major += 1

new_version = f"{major}.{minor}.{patch}"

new_content = re.sub(
    r'VERSION = "\d+\.\d+\.\d+"',
    f'VERSION = "{new_version}"',
    content
)

setup_file.write_text(new_content)
print(f"Bumped version to {new_version}")
