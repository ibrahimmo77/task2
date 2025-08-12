n, m = map(int, input().split())

matrix = []
for _ in range(n):
    row = input()
    if len(row) < m:
        row += " " * (m - len(row)) 
    matrix.append(row)

text = ""
for col in range(m):
    for row in range(n):
        text += matrix[row][col]

final = ""
i = 0
while i < len(text):
    if text[i].isalnum():
        final += text[i]
        i += 1
    else:
        if i > 0 and i < len(text) - 1:
            if text[i-1].isalnum() and text[i+1].isalnum():
                final += " "
        i += 1

print(final)