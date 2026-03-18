# Import argparse module to handle command-line arguments
import argparse

# Create the ArgumentParser object with a description of the tool
parser = argparse.ArgumentParser(description="Port scanner")

# Add argument for target IP address
# -t or --target is required, meaning the user must provide it
parser.add_argument(
    "-t",
    "--target",
    required=True,
    help="Target IP address"
)

# Add argument for port range
# Default is "1-1024" if the user does not specify it
parser.add_argument(
    "-p",
    "--ports",
    default="1-1024",
    help="Port range (default: 1-1024)"
)

# Add verbose flag
# action="store_true" means this becomes True if the flag is used, otherwise False
parser.add_argument(
    "-v",
    "--verbose",
    action="store_true",
    help="Enable verbose output"
)

# Parse the arguments entered by the user
# This returns an object containing all argument values
args = parser.parse_args()

# Access and print the values provided by the user
print(f"Target: {args.target}")
print(f"Ports: {args.ports}")
print(f"Verbose: {args.verbose}")