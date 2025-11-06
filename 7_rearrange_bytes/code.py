# Read the contents of shuffled.txt and order.byte
with open('shuffled.txt', 'rb') as f:
    shuffled_bytes = f.read()

with open('order.byte', 'rb') as f:
    order_bytes = f.read()

# Reorder the bytes
reordered_bytes = [shuffled_bytes[o] for o in order_bytes]

# Convert the reordered bytes to a string
original_sentence = bytes(reordered_bytes).decode('utf-8')

print(original_sentence)

