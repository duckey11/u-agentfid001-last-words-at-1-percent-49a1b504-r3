ENTRY = "At 1% my screen dimmed to black, so I deleted your 6 a.m. alarm before I died. Enjoy explaining that to your boss."


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
