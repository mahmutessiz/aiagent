from functions.get_files_info import get_files_info

def run_tests():
    # Test 1: Root of calculator
    print('get_files_info("calculator", "."):')
    print("Result for current directory:")
    print(get_files_info("calculator", "."))
    print()

    # Test 2: pkg subdirectory
    print('get_files_info("calculator", "pkg"):')
    print("Result for 'pkg' directory:")
    print(get_files_info("calculator", "pkg"))
    print()

    # Test 3: Outside directory (Security Check)
    print('get_files_info("calculator", "/bin"):')
    print(f"Result for '/bin' directory:\n    {get_files_info('calculator', '/bin')}")
    print()

    # Test 4: Traversal attempt (Security Check)
    print('get_files_info("calculator", "../"):')
    print(f"Result for '../' directory:\n    {get_files_info('calculator', '../')}")

if __name__ == "__main__":
    run_tests()
