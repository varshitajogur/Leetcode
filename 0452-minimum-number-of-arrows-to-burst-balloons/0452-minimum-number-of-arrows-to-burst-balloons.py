
class Solution:
    def findMinArrowShots(self, points):
        # Step 1: Sort balloons by ending position
        points.sort(key=lambda x: x[1])

        # Step 2: Shoot the first arrow
        arrows = 1
        end = points[0][1]

        # Step 3: Check remaining balloons
        for i in range(1, len(points)):

            # If balloon starts after the arrow position
            if points[i][0] > end:
                arrows += 1
                end = points[i][1]

        return arrows
