# Bubble
# Selection
# Merge

# sorting.py

class SortingAlgorithms:

    @staticmethod
    def bubble_sort(arr):
        a = arr.copy()
        n = len(a)

        for i in range(n):
            for j in range(0, n - i - 1):
                if a[j] > a[j + 1]:
                    a[j], a[j + 1] = a[j + 1], a[j]
        return a


    @staticmethod
    def selection_sort(arr):
        a = arr.copy()
        n = len(a)

        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                if a[j] < a[min_idx]:
                    min_idx = j
            a[i], a[min_idx] = a[min_idx], a[i]
        return a

    @staticmethod
    def merge_sort(arr):
        if len(arr) <= 1:
            return arr.copy()

        mid = len(arr) // 2
        left = SortingAlgorithms.merge_sort(arr[:mid])
        right = SortingAlgorithms.merge_sort(arr[mid:])

        return SortingAlgorithms._merge(left, right)

    @staticmethod
    def _merge(left, right):
        result = []
        i = j = 0

        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        result.extend(left[i:])
        result.extend(right[j:])
        return result

    @staticmethod
    def bubble_sort_steps(arr):
        a = arr.copy()
        n = len(a)

        for i in range(n):
            for j in range(0, n - i - 1):
                yield a.copy(), {"compare": [j, j + 1]}
                if a[j] > a[j + 1]:
                    a[j], a[j + 1] = a[j + 1], a[j]
                    yield a.copy(), {"swap": [j, j + 1]}

    @staticmethod
    def selection_sort_steps(arr):
        a = arr.copy()
        n = len(a)

        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                yield a.copy(), {"compare": [j]}
                if a[j] < a[min_idx]:
                    min_idx = j
            a[i], a[min_idx] = a[min_idx], a[i]
            yield a.copy(), {"swap": [i]}

    @staticmethod
    def merge_sort_steps(arr):
        a = arr.copy()
        n = len(a)
        width = 1

        while width < n:
            for i in range(0, n, 2 * width):
                left = a[i:i + width]
                right = a[i + width:i + 2 * width]
                merged = []
                i1 = i2 = 0
                while i1 < len(left) and i2 < len(right):
                    if left[i1] <= right[i2]:
                        merged.append(left[i1])
                        i1 += 1
                    else:
                        merged.append(right[i2])
                        i2 += 1
                merged.extend(left[i1:])
                merged.extend(right[i2:])
                a[i:i + len(merged)] = merged
                yield a.copy(), None
            width *= 2
        yield a.copy(), None
