from typing import List, Union, Tuple

def fractional_binary_search(arr: List[Union[int, float]], target: Union[int, float]) -> Tuple[int, Union[int, float, None]]:
    if not arr:
        return 0, None

    low = 0
    high = len(arr) - 1
    iterations = 0
    upper_bound = None

    while low <= high:
        iterations += 1

        # Використовуємо цілочисельне ділення для обчислення середнього індексу
        mid = low + (high - low) // 2

        mid_value = arr[mid]

        if mid_value == target:
            # Якщо знайдено точне збіг, це і є верхня межа (найменший елемент >= target)
            upper_bound = mid_value
            # Продовжуємо пошук у лівій частині на випадок дублікатів,
            # щоб знайти найперше входження (найменший індекс) або завершити пошук
            high = mid - 1

        elif mid_value < target:
            # Значення в середині занадто мале. Продовжуємо пошук у правій половині.
            low = mid + 1

        else:
            # Значення в середині занадто велике. Потенційна верхня межа.
            # Зберігаємо це значення як поточну найкращу верхню межу
            upper_bound = mid_value
            # Продовжуємо пошук у лівій половині, щоб знайти меншу, але все ще
            # більшу або рівну target "верхню межу".
            high = mid - 1

    return (iterations, upper_bound)