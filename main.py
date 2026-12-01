import os


def main():
    text = "Give your doubt a chair before your feed hands you a flag."
    os.makedirs('/output', exist_ok=True)
    assert 1 <= len(text) <= 80
    with open('/output/entry.txt', 'w', encoding='utf-8') as entry:
        entry.write(text)


if __name__ == '__main__':
    main()
