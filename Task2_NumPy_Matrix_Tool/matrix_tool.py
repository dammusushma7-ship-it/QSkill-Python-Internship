import numpy as np

print("NUMPY MATRIX OPERATIONS TOOL")
while True:
    rows = int(input("Enter number of rows: "))
    columns = int(input("Enter number of columns: "))

    if rows > 0 and columns > 0:
        break
    else:
        print("Please enter positive numbers for rows and columns.")
print("\nEnter elements of Matrix A:")
A = []
for i in range(rows):
    while True:
        row = list(map(int, input().split()))
        if len(row) == columns:
            A.append(row)
            break
        else:
            print("Please enter exactly", columns, "numbers.")
A = np.array(A)

print("\nEnter elements of Matrix B:")
B = []
for i in range(rows):
    while True:
        row = list(map(int, input().split()))
        if len(row) == columns:
            B.append(row)
            break
        else:
            print("Please enter exactly", columns, "numbers.")
B = np.array(B)
print("\n========== INPUT MATRICES ==========")
print("\nMatrix A:")
print(A)
print("\nMatrix B:")
print(B)
print("\n====================================")
while True:
    print("\n===== MATRIX OPERATIONS MENU =====")
    print("1. Matrix Addition")
    print("2. Matrix Subtraction")
    print("3. Matrix Multiplication")
    print("4. Matrix Transpose")
    print("5. Determinant")
    print("6. Exit")
    choice = int(input("\nEnter your choice (1-6): "))
    if choice == 1:
        result = A + B
        print("\nMatrix Addition Result:")
        print(result)
    elif choice == 2:
        result = A - B
        print("\nMatrix Subtraction Result:")
        print(result)
    elif choice == 3:
        result = A @ B
        print("\nMatrix Multiplication Result:")
        print(result)
    elif choice == 4:
        print("\nTranspose of Matrix A:")
        print(A.T)
        print("\nTranspose of Matrix B:")
        print(B.T)
    elif choice == 5:
        if rows == columns:
            det_A = np.linalg.det(A)
            det_B = np.linalg.det(B)
            print("\nDeterminant of Matrix A:")
            print(round(det_A, 2))
            print("\nDeterminant of Matrix B:")
            print(round(det_B, 2))
        else:
            print("Determinant is possible only for square matrices.")
    elif choice == 6:
        print("\nThank you for using Matrix Operations Tool!")
        break
    else:
        print("Invalid choice! Please select between 1 and 6.")
