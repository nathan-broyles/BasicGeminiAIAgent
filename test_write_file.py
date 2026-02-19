from functions.write_file import write_file

def test_write_file(directory, content):
    # Test with valid directory
    result = write_file("calculator", directory, content)
    print(f'Result for {directory}: \n{result}')



test_write_file("lorem.txt", "wait, this isn't lorem ipsum")
test_write_file("pkg/morelorem.txt", "lorem ipsum dolor sit amet")
test_write_file("/tmp/temp.txt", "this should not be allowed")
