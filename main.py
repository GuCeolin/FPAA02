def find_min_max(arr, low, high):
    """
    Finds the maximum and minimum elements in a subarray arr[low..high]
    using the divide and conquer approach.

    Args:
        arr (list): The list of numbers.
        low (int): The starting index of the subarray.
        high (int): The ending index of the subarray.

    Returns:
        tuple: A tuple containing (min_element, max_element).
    """
    if low == high:
        return (arr[low], arr[low])

    if high == low + 1:
        if arr[low] > arr[high]:
            return (arr[high], arr[low])
        else:
            return (arr[low], arr[high])

    mid = (low + high) // 2

    min_left, max_left = find_min_max(arr, low, mid)
    min_right, max_right = find_min_max(arr, mid + 1, high)

    final_min = min(min_left, min_right)
    final_max = max(max_left, max_right)

    return (final_min, final_max)


if __name__ == "__main__":

    input_string = input("Enter a list of numbers separated by spaces: ")

    try:

        number_list = [int(num) for num in input_string.split()]

        if not number_list:
            print("The list is empty.")
        else:
            print(f"Analyzing list: {number_list}")
            list_size = len(number_list)
            min_element, max_element = find_min_max(number_list, 0, list_size - 1)

            print(f"-> Smallest element found: {min_element}")
            print(f"-> Largest element found: {max_element}")

    except ValueError:
        print("Invalid input. Please ensure you enter only numbers separated by spaces.")