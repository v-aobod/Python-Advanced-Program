#
# Complete the 'rotateLeft' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts following parameters:
#  1. INTEGER d
#  2. INTEGER_ARRAY arr
#

def rotateLeft(d, arr):
    """
    Rotates the array to the left by d positions.

    Args:
        d (int): Number of left rotations.
        arr (list[int]): Array to rotate.

    Returns:
        list[int]: Rotated array.
    """
    n = len(arr)
    d = d % n  # Handle cases where d > n
    return arr[d:] + arr[:d]

if __name__ == '__main__':

    d = 4
    arr = [1, 2, 3 ,4 ,5]

    result = rotateLeft(d, arr)
    print(result)

    assert result == [5, 1, 2, 3, 4]
