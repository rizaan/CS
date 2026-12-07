# CyberShelter CS — Rizaan Mohammed

Scripts and deliverables from the CyberShelter Infosec Fresher-to-Track programme.
Each week's work is added to this repository.

## Week 3 — Scripting, Automation & Version Control

### Bash (`week3/bash/`)

| Script | Purpose |
| --- | --- |
| `greet_user.sh` | Greets the current user by username |
| `file_info.sh <file>` | Checks a file exists and reports its size |
| `ping_sweep.sh [ip ...]` | Pings a list of IPs and reports UP / DOWN |
| `validate_arg.sh <port>` | Validates a port-number argument |
| `reverse_string.sh "<text>"` | Reverses a string using a function |
| `hash_file.sh <file>` | Prints MD5 and SHA256 of a file |
| `recon.sh <target>` | whois + nmap + dig recon, timestamped output, logging, cron-ready |

### Python (`week3/python/`)

| Script | Purpose |
| --- | --- |
| `prime_checker.py` | Classifies numbers as prime / not prime |
| `list_reverser.py` | Reverses a list without `reverse()` |
| `word_counter.py` | Word frequency using a dict |
| `comprehension_rewrite.py` | Loop vs list comprehension |
| `safe_input.py` | Exception-handled user input |
| `ip_validator.py --file ips.txt` | Validates a file of IPs with argparse + ipaddress |
| `github_user.py [user]` | Calls the GitHub REST API and prints 5 fields |

All Bash scripts pass ShellCheck with zero warnings.
