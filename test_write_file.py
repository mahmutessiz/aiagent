from functions.write_file import write_file

def main():
    # Test Case 1: Standard file write in the working directory
    res1 = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print(res1)

    # Test Case 2: Writing to a sub-directory (should create 'pkg/')
    res2 = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print(res2)

    # Test Case 3: Attempting to write outside the working directory
    res3 = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print(res3)

if __name__ == "__main__":
    main()
