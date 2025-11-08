import math

def find_period(L, g):
    T = 2 * math.pi * math.sqrt(L / g)
    return T

def main():
    g = 9.81
    print("L (m)\tT (s)")
    for L in range(1, 11):  # 1'den 10'a kadar
        period = find_period(L, g)
        print(f"{L}\t{period:.2f}")

if __name__ == "__main__":
    main()
