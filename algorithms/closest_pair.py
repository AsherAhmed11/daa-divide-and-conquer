import math

def distance(point1, point2):
    """Calculate Euclidean distance between two points."""
    return math.sqrt((point1[0] - point2[0]) ** 2 + (point1[1] - point2[1]) ** 2)

def brute_force_closest_pair(points):
    """A brute-force approach to finding the closest pair in a small set of points."""
    min_dist = float('inf')
    closest_pair = None
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            dist = distance(points[i], points[j])
            if dist < min_dist:
                min_dist = dist
                closest_pair = (points[i], points[j])
    return closest_pair, min_dist

def closest_pair_recursive(points_sorted_by_x, points_sorted_by_y):
    """A recursive divide and conquer approach to find the closest pair of points."""
    n = len(points_sorted_by_x)
    if n <= 3:
        return brute_force_closest_pair(points_sorted_by_x)
    
    mid = n // 2
    left_by_x = points_sorted_by_x[:mid]
    right_by_x = points_sorted_by_x[mid:]
    midpoint = points_sorted_by_x[mid][0]
    
    left_by_y = list(filter(lambda x: x[0] <= midpoint, points_sorted_by_y))
    right_by_y = list(filter(lambda x: x[0] > midpoint, points_sorted_by_y))

    (closest_pair_left, dist_left) = closest_pair_recursive(left_by_x, left_by_y)
    (closest_pair_right, dist_right) = closest_pair_recursive(right_by_x, right_by_y)
    
    min_dist = min(dist_left, dist_right)
    closest_pair = closest_pair_left if dist_left < dist_right else closest_pair_right

    strip = [point for point in points_sorted_by_y if abs(point[0] - midpoint) < min_dist]
    for i in range(len(strip)):
        for j in range(i + 1, min(i + 7, len(strip))):
            d = distance(strip[i], strip[j])
            if d < min_dist:
                min_dist = d
                closest_pair = (strip[i], strip[j])
    
    return closest_pair, min_dist

def find_closest_pair(points):
    """Main function to find the closest pair of points using divide and conquer."""
    points_sorted_by_x = sorted(points, key=lambda x: x[0])
    points_sorted_by_y = sorted(points, key=lambda x: x[1])
    return closest_pair_recursive(points_sorted_by_x, points_sorted_by_y)

def read_points_from_file(filename):
    """Read points from a file and return them as a list of tuples."""
    with open(filename, 'r') as f:
        points = [tuple(map(int, line.strip().split())) for line in f]
    return points

def main():
    filename = "data/closest_pair_input/input0.txt"  # Example file
    points = read_points_from_file(filename)
    closest_pair, distance = find_closest_pair(points)
    print(f"Closest pair: {closest_pair} with distance {distance}")

if __name__ == "__main__":
    main()
