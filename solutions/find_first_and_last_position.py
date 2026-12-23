def searchRange(nums:list[int], target:int) -> list[int]:
    def find_boundary(find_first:bool)-> int:
        left, right = 0, len(nums) - 1
        boundary = -1

        while left <= right:
            mid = left + (right - left) // 2

            if nums[mid] == target:
                boundary = mid

                if find_first:
                    right = mid - 1
                else:
                    left = mid + 1

            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return boundary
    first = find_boundary(True)
    last = find_boundary(False)

    return [first, last]

# Manual test
nums = [5, 7, 7, 8, 8, 10]
target = 8

print("Target range:", searchRange(nums, target))