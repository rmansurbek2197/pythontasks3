import os

def print_directory_tree(directory, level=0):
    for item in os.listdir(directory):
        item_path = os.path.join(directory, item)
        if os.path.isdir(item_path):
            print('  ' * level + item + '/')
            print_directory_tree(item_path, level + 1)
        else:
            print('  ' * level + item)

def main():
    current_directory = os.getcwd()
    print_directory_tree(current_directory)

if __name__ == '__main__':
    main()

def get_directory_size(directory):
    total_size = 0
    for dirpath, dirnames, filenames in os.walk(directory):
        for f in filenames:
            fp = os.path.join(dirpath, f)
            total_size += os.path.getsize(fp)
    return total_size

def print_directory_info(directory):
    print(f'Directory: {directory}')
    print(f'Size: {get_directory_size(directory)} bytes')
    print(f'Files: {len(os.listdir(directory))}')

def main2():
    current_directory = os.getcwd()
    print_directory_info(current_directory)

if __name__ == '__main__':
    main()
    main2()

import stat
import time

def print_file_permissions(file_path):
    file_stat = os.stat(file_path)
    permissions = stat.filemode(file_stat.st_mode)
    print(f'Permissions: {permissions}')

def print_file_last_modified(file_path):
    file_stat = os.stat(file_path)
    modified_time = time.ctime(file_stat.st_mtime)
    print(f'Last modified: {modified_time}')

def main3():
    current_directory = os.getcwd()
    for item in os.listdir(current_directory):
        item_path = os.path.join(current_directory, item)
        if os.path.isfile(item_path):
            print(f'File: {item}')
            print_file_permissions(item_path)
            print_file_last_modified(item_path)
            print()

if __name__ == '__main__':
    main()
    main2()
    main3()