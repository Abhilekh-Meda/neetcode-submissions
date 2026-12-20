class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        requeue_count = 0
        while len(students) > 0:

            if requeue_count == len(students):
                return len(students)

            if students[0] == sandwiches[0]:
                sandwiches.pop(0)
                students.pop(0)
                requeue_count = 0
            else:
                tmp = students.pop(0)
                students.append(tmp)
                requeue_count += 1
        return 0