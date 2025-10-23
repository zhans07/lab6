data = ["Kazakhstan", "USA", "Japan", "Germany"]

with open("data.txt", "w") as f:
    for item in data:
        f.write(item + "\n")
