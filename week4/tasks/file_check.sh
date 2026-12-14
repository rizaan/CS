#!/bin/bash
# file_check.sh - Checks whether a given file exists
set -euo pipefail

# Check whether an argument was provided
if [[ $# -eq 0 ]]; then
    echo "Error: Please provide a filename."
    echo "Usage: ./file_check.sh <filename>"
    exit 1
fi

file="$1"

# Check whether the path exists
if [[ ! -e "$file" ]]; then
    echo "Error: '$file' does not exist."
    exit 2
fi

# Check whether the path is a regular file
if [[ ! -f "$file" ]]; then
    echo "Error: '$file' is not a regular file."
    exit 3
fi

# Check whether the file is readable
if [[ ! -r "$file" ]]; then
    echo "Error: '$file' is not readable."
    exit 4
fi

echo "Success: '$file' exists and is readable."
exit 0
