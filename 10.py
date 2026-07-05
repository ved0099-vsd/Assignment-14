def main():
    Largest = lambda no1, no2, no3: no1 if no1 > no2 and no1 > no3 else (no2 if no2 > no3 else no3)
    print(Largest(10, 50, 30))

if __name__ == "__main__":
    main()