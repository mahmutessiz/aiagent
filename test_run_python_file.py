from functions.run_python_file import run_python_file

def main():
    # Success cases
    print(run_python_file("calculator", "main.py"))
    print("-" * 20)
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    print("-" * 20)
    print(run_python_file("calculator", "tests.py"))
    print("-" * 20)
    
    # Error cases
    print(run_python_file("calculator", "../main.py"))
    print("-" * 20)
    print(run_python_file("calculator", "nonexistent.py"))
    print("-" * 20)
    print(run_python_file("calculator", "lorem.txt"))

if __name__ == "__main__":
    main()
