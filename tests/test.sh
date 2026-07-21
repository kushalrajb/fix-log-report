#!/bin/bash
mkdir -p /logs/verifier

# 1. Search the entire container for our test file
TEST_FILE=$(find / -name "test_outputs.py" -type f 2>/dev/null | grep -v "/proc" | head -n 1)

# 2. Run pytest directly on the dynamically found file
pytest "$TEST_FILE" --ctrf /logs/verifier/ctrf.json

# 3. Create the required reward file based on whether pytest passed (0) or failed
if [ $? -eq 0 ]; then
    echo -n "1" > /logs/verifier/reward.txt
else
    echo -n "0" > /logs/verifier/reward.txt
fi
