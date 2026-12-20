class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        students_queued = len(students)
        count = {0: students.count(0), 1: students.count(1)}
        for s in sandwiches:
            if count[s] > 0:
                count[s] -= 1
                students_queued -= 1
            else:
                return students_queued
        return 0