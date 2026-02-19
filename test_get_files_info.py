from functions.get_files_info import get_files_info

def test_get_files_info(directory):
    # Test with valid directory
    result = get_files_info("calculator", directory)
    print(f'Result for {directory}: \n{result}')



test_get_files_info(".")
test_get_files_info("pkg")
test_get_files_info("/bin")
test_get_files_info("../")