import base64

# 1. Define the input hex string
hex_input = "49276d206b696c6c696e6720796f757220627261696e206c696b65206120706f69736f6e6f7573206d757368726f6f6d"

# 2. Rule Check: Convert the hex string immediately to raw bytes
# This turns the hex pairs into raw binary data.
raw_bytes = bytes.fromhex(hex_input)

# 3. Encode the raw bytes into base64 bytes, then decode to a string for printing
base64_output = base64.b64encode(raw_bytes).decode('utf-8')

# 4. Verify the result
expected_output = "SSdtIGtpbGxpbmcgeW91ciBicmFpbiBsaWtlIGEgcG9pc29ub3VzIG11c2hyb29t"

print(f"Result:   {base64_output}")
print(f"Expected: {expected_output}")
print(f"Match?    {base64_output == expected_output}")

# Optional: See what the string actually says in plain text
print(f"Plaintext: {raw_bytes.decode('utf-8')}")
