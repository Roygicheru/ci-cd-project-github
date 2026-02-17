import re, pathlib

setup_file = pathlib.Path("setup.py")
content = setup_file.read_text()

# Match optional build segment
match = re.search(r'VERSION = "(\d+)\.(\d+)\.(\d+)(?:\.(\d+))?"', content)
if not match:
    raise SystemExit("VERSION not found in setup.py")

major, minor, patch, build = match.groups()
major, minor, patch = int(major), int(minor), int(patch)
build = int(build) if build else 0

# bump build counter
build += 1
if build >= 1000:  # rollover build counter
    build = 0
    patch += 1

# rollover patch
if patch >= 100:
    patch = 0
    minor += 1

# rollover minor
if minor >= 10:
    minor = 0
    major += 1

# internal version with build metadata
internal_version = f"{major}.{minor}.{patch}.{build}"
# published semver (strip build)
published_version = f"{major}.{minor}.{patch}"

new_content = re.sub(
    r'VERSION = "\d+\.\d+\.\d+(?:\.\d+)?"',
    f'VERSION = "{internal_version}"',
    content
)

setup_file.write_text(new_content)
print(f"Bumped version to {internal_version} (will publish as {published_version})")
