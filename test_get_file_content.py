from functions.get_file_content import get_file_content

def test_get_file_content(file):
    result = get_file_content("calculator", file)
    print(f'Result for {file}: \n{result}')


test_get_file_content("lorem.txt")
test_get_file_content("main.py")
test_get_file_content("pkg/calculator.py")
test_get_file_content("/bin/cat")
test_get_file_content("pkg/does_not_exist.py")