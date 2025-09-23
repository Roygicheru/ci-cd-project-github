import re, pathlib, os

setup_file = pathlib.Path("setup.py")
content = setup_file.read_text()

match = re.search(r'VERSION = "(\d+)\.(\d+)\.(\d+)"', content)
if not match:
    raise SystemExit("VERSION not found in setup.py")

major, minor, patch = map(int, match.groups())

# bump patch
patch += 1
if patch >= 100:
    patch = 0
    minor += 1
if minor >= 10:
    minor = 0
    major += 1

# add CircleCI build number if available
build_num = os.getenv("CIRCLE_BUILD_NUM")
if build_num:
    new_version = f"{major}.{minor}.{patch}.{build_num}"
else:
    new_version = f"{major}.{minor}.{patch}"

new_content = re.sub(
    r'VERSION = "\d+\.\d+\.\d+"',
    f'VERSION = "{new_version}"',
    content
)

setup_file.write_text(new_content)
print(f"Bumped version to {new_version}")
