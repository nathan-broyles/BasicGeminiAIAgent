from functions.run_python_file import run_python_file

def test_run_python_file(directory, file_path, args=None):
    # Test with valid directory
    result = run_python_file(directory, file_path, args)
    print(f'Result for {directory}/{file_path}: \n{result}')



test_run_python_file("calculator", "main.py")
test_run_python_file("calculator", "main.py", ["3 + 5"])
test_run_python_file("calculator", "tests.py")
test_run_python_file("calculator", "../main.py")
test_run_python_file("calculator", "nonexistent.py")
test_run_python_file("calculator", "lorem.txt")