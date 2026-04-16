# Write a Python program to implement a context manager using the with statement.

class ContextManager:

    def __init__(self, file):
        self.file=file
        self.file_data = None
        
    
    def __enter__(self):
        print(f'opening {self.file}')
        self.file_data = open('day30file.txt', 'r')  # Open the file and return the file object
        return self.file_data

    def __exit__(self, exc_type, exc_value, traceback):
        print(f'closing {self.file}')
        self.file_data.close()  # Ensure the file is closed


with ContextManager('day30file.txt') as f:
    data=f.read()
    print(data)

print('code is done!')