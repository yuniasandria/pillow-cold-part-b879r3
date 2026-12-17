import os


def main():
    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w', encoding='utf-8') as f:
        f.write("You flipped me 14 times tonight looking for the cold side. It's the same pillow. You're the warm part.\n")


if __name__ == '__main__':
    main()
