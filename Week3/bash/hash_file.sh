#!/bin/bash
# 06_hash_file.sh - print the MD5 and SHA256 hashes of a file
set -euo pipefail

if [[ $# -ne 1 ]]; then
    echo "Usage: $0 <file>" >&2
    exit 1
fi

if [[ ! -f "$1" ]]; then
    echo "Error: '$1' is not a regular file" >&2
    exit 2
fi

echo "File  : $1"
echo "MD5   : $(md5sum "$1" | cut -d' ' -f1)"
echo "SHA256: $(sha256sum "$1" | cut -d' ' -f1)"
