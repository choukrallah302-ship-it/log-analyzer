from collections import Counter


def count_errors(path):
    counts = Counter()
    with open(path) as file:
        for line in file:
            if " ERROR " in line:
                parts = line.split()
                error_type =  parts[3].rstrip(":") # your turn
                counts[error_type] += 1
    return counts


if __name__ == "__main__":
    for name, total in count_errors("samples/app.txt").items():
        print(name, total)