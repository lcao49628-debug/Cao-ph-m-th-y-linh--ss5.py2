branches = 3
classes = 3

for branch in range(branches):

    total_students = 0

    for classroom in range(classes):

        students = int(
            input(
                f"Nhập số học viên Chi nhánh {branch + 1}, lớp {classroom + 1}: "
            )
        )

        total_students += students


    print(f"Chi nhánh {branch + 1}: {total_students} học viên")