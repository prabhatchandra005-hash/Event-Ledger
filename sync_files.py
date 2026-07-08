#!/usr/bin/env python3
import os
import shutil
from pathlib import Path

base_dir = r'C:\Users\prabh\IdeaProjects\Test'
src_base = os.path.join(base_dir, 'src', 'prabhat')
dst_base = base_dir

# Define all copy operations
copy_operations = [
    {
        'name': 'gateway/src/main/java',
        'src': os.path.join(src_base, 'gateway', 'src', 'main', 'java'),
        'dst': os.path.join(dst_base, 'gateway', 'src', 'main', 'java')
    },
    {
        'name': 'account-service/src/main/java',
        'src': os.path.join(src_base, 'account-service', 'src', 'main', 'java'),
        'dst': os.path.join(dst_base, 'account-service', 'src', 'main', 'java')
    },
    {
        'name': 'gateway/src/main/resources',
        'src': os.path.join(src_base, 'gateway', 'src', 'main', 'resources'),
        'dst': os.path.join(dst_base, 'gateway', 'src', 'main', 'resources')
    },
    {
        'name': 'account-service/src/main/resources',
        'src': os.path.join(src_base, 'account-service', 'src', 'main', 'resources'),
        'dst': os.path.join(dst_base, 'account-service', 'src', 'main', 'resources')
    },
    {
        'name': 'gateway/src/test/java',
        'src': os.path.join(src_base, 'gateway', 'src', 'test', 'java'),
        'dst': os.path.join(dst_base, 'gateway', 'src', 'test', 'java')
    }
]

# Verify critical files after copy
critical_files = [
    r'gateway\src\main\java\com\eventledger\gateway\exception\DuplicateEventException.java',
    r'gateway\src\main\java\com\eventledger\gateway\exception\GlobalExceptionHandler.java',
    r'gateway\src\main\java\com\eventledger\gateway\exception\ResourceNotFoundException.java',
    r'account-service\src\main\java\com\eventledger\account\config\TraceIdFilter.java'
]

def copy_tree(src, dst):
    """Copy a directory tree, overwriting existing files."""
    try:
        if not os.path.exists(src):
            return {'success': False, 'files': 0, 'error': f'Source not found: {src}'}

        # Create destination if needed
        os.makedirs(dst, exist_ok=True)

        file_count = 0
        
        if os.path.exists(dst):
            shutil.rmtree(dst)
        shutil.copytree(src, dst)
        
        # Count files
        for root, dirs, files in os.walk(dst):
            file_count += len(files)

        return {'success': True, 'files': file_count, 'error': None}
    except Exception as e:
        return {'success': False, 'files': 0, 'error': str(e)}

print('=' * 40)
print('FILE SYNCHRONIZATION')
print('=' * 40)
print()

total_files = 0
success_count = 0

# Execute all copy operations
for op in copy_operations:
    print(f"Copying: {op['name']}")
    result = copy_tree(op['src'], op['dst'])
    if result['success']:
        print(f"  ✓ Success - {result['files']} files copied")
        total_files += result['files']
        success_count += 1
    else:
        print(f"  ✗ {result['error']}")
    print()

print('=' * 40)
print('COPY SUMMARY')
print('=' * 40)
print(f"Total operations: {len(copy_operations)}")
print(f"Successful: {success_count}")
print(f"Total files copied: {total_files}")
print()

print('=' * 40)
print('VERIFYING CRITICAL FILES')
print('=' * 40)
print()

all_critical_exist = True
for file_path in critical_files:
    full_path = os.path.join(dst_base, file_path)
    if os.path.exists(full_path):
        print(f"✓ {file_path}")
    else:
        print(f"✗ {file_path} - NOT FOUND")
        all_critical_exist = False

print()
print('=' * 40)
if all_critical_exist and success_count == len(copy_operations):
    print('✓ SYNCHRONIZATION COMPLETED SUCCESSFULLY')
    exit(0)
else:
    print('✗ SYNCHRONIZATION COMPLETED WITH ISSUES')
    exit(1)
