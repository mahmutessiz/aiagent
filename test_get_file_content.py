from functions.get_file_content import get_file_content

def run_tests():
    # 1. Lorem Ipsum - Keep this one small
    print('get_file_content("calculator", "lorem.txt"):')
    print(get_file_content("calculator", "lorem.txt")) 
    print("-" * 10)

    # 2. Main File - PRINT FULL CONTENT
    print('get_file_content("calculator", "main.py"):')
    print(get_file_content("calculator", "main.py"))
    print("-" * 10)

    # 3. Calculator File - PRINT FULL CONTENT
    print('get_file_content("calculator", "pkg/calculator.py"):')
    print(get_file_content("calculator", "pkg/calculator.py"))
    print("-" * 10)

    # 4. Security Check
    print('get_file_content("calculator", "/bin/cat"):')
    print(get_file_content("calculator", "/bin/cat"))
    print("-" * 10)

    # 5. Missing File
    print('get_file_content("calculator", "pkg/does_not_exist.py"):')
    print(get_file_content("calculator", "pkg/does_not_exist.py"))

if __name__ == "__main__":
    run_tests()
