
from dbf import Table, READ_WRITE
import os

test_file = "test.dbf"

if os.path.exists(test_file):
    os.remove(test_file)

# Create table with field specs
table = Table(test_file, 'student_id C(20); name C(20)')
table = table.open(mode=READ_WRITE)

with table:
    table.append(('2024001', 'Zhang San'))
    table.append(('2024002', 'Li Si'))

print("DBF file created successfully!")

if os.path.exists(test_file):
    print(f"File size: {os.path.getsize(test_file)} bytes")
    os.remove(test_file)
