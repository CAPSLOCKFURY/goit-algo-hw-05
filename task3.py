import timeit


# 1. Алгоритм Кнута-Морріса-Пратта (KMP)
def compute_lps(pattern):
    lps = [0] * len(pattern)
    length = 0
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
    return lps


def kmp_search(text, pattern):
    M = len(pattern)
    N = len(text)
    lps = compute_lps(pattern)
    i = 0
    j = 0
    while i < N:
        if pattern[j] == text[i]:
            i += 1
            j += 1
        if j == M:
            return i - j
        elif i < N and pattern[j] != text[i]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return -1


# 2. Алгоритм Боєра-Мура
def bad_char_heuristic(string, size):
    bad_char = [-1] * 65536  # Для підтримки Unicode
    for i in range(size):
        bad_char[ord(string[i])] = i
    return bad_char


def boyer_moore_search(text, pattern):
    m = len(pattern)
    n = len(text)
    bad_char = bad_char_heuristic(pattern, m)
    s = 0
    while s <= n - m:
        j = m - 1
        while j >= 0 and pattern[j] == text[s + j]:
            j -= 1
        if j < 0:
            return s
        else:
            s += max(1, j - bad_char[ord(text[s + j])])
    return -1


# 3. Алгоритм Рабіна-Карпа
def rabin_karp_search(text, pattern):
    d = 256
    q = 101
    M = len(pattern)
    N = len(text)
    p = 0
    t = 0
    h = 1
    if M > N: return -1

    for i in range(M - 1):
        h = (h * d) % q

    for i in range(M):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q

    for i in range(N - M + 1):
        if p == t:
            if text[i:i + M] == pattern:
                return i
        if i < N - M:
            t = (d * (t - ord(text[i]) * h) + ord(text[i + M])) % q
            if t < 0:
                t = t + q
    return -1


def read_text_file(file):
    with open(file, 'r', encoding='utf-8') as f:
        return f.read()


text1 = read_text_file('стаття1.txt')
text2 = read_text_file('стаття2.txt')

# Вибір підрядків
# Стаття 1 (Алгоритми)
sub1_real = "алгоритм"  # Часто зустрічається
sub1_fake = "мікрохвильова"  # Вигаданий

# Стаття 2 (Рекомендаційні системи)
sub2_real = "рекомендаці"  # Корінь теми статті
sub2_fake = "синхрофазотрон"  # Вигаданий

# === Вимірювання часу ===

algorithms = [
    ("Boyer-Moore", boyer_moore_search),
    ("KMP", kmp_search),
    ("Rabin-Karp", rabin_karp_search)
]

results = {}

print(f"{'Algorithm':<15} | {'Text':<10} | {'Type':<10} | {'Time (sec)'}")
print("-" * 55)

if __name__ == "__main__":
    for name, func in algorithms:
        t1_real = timeit.timeit(lambda: func(text1, sub1_real), number=1000)
        t1_fake = timeit.timeit(lambda: func(text1, sub1_fake), number=1000)

        t2_real = timeit.timeit(lambda: func(text2, sub2_real), number=1000)
        t2_fake = timeit.timeit(lambda: func(text2, sub2_fake), number=1000)

        results[name] = {
            "text1_real": t1_real, "text1_fake": t1_fake,
            "text2_real": t2_real, "text2_fake": t2_fake
        }

        print(f"{name:<15} | Text 1     | Real       | {t1_real:.5f}")
        print(f"{name:<15} | Text 1     | Fake       | {t1_fake:.5f}")
        print(f"{name:<15} | Text 2     | Real       | {t2_real:.5f}")
        print(f"{name:<15} | Text 2     | Fake       | {t2_fake:.5f}")
