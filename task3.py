import timeit
import matplotlib.pyplot as plt
import numpy as np

#Boyer-Moore Algorithm Implementation
def build_shift_table(pattern):
    table = {}
    length = len(pattern)
    #Process all characters except the last one
    for index, char in enumerate(pattern[:-1]):
        table[char] = length - index - 1
    #Ensure the last character has an entry (shift = full pattern length if not present)
    if pattern[-1] not in table:
        table[pattern[-1]] = length
    return table

def boyer_moore_search(text, pattern):
    #If pattern is empty, return match at index 0
    if not pattern:
        return 0
    #If pattern longer than text, no match possible
    if len(pattern) > len(text):
        return -1
 
    shift_table = build_shift_table(pattern)
    i = 0                    #Current index in text
    m = len(pattern)         #Pattern length
    n = len(text)            #Text length

    #Slide pattern over text
    while i <= n - m:
        j = m - 1            #Start comparing from the end of the pattern
        #Match characters from right to left
        while j >= 0 and text[i + j] == pattern[j]:
            j -= 1
        #If full match found, return starting index
        if j < 0:
            return i
        #Shift pattern based on the mismatched character in text
        i += shift_table.get(text[i + m - 1], m)
    #Pattern not found
    return -1

#Knuth-Morris-Pratt (KMP) Algorithm
def compute_lps(pattern):
    m = len(pattern)
    lps = [0] * m            #Initialize LPS array
    length = 0               #Length of previous longest prefix suffix
    i = 1

    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                #Fall back in the pattern using previously computed LPS values
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1
    return lps

def kmp_search(text, pattern):
    #If pattern is empty, return match at index 0
    if not pattern:
        return 0
    #If pattern longer than text, no match possible
    if len(pattern) > len(text):
        return -1
        
    m = len(pattern)
    n = len(text)
    lps = compute_lps(pattern)
    i = j = 0                #i: index for text, j: index for pattern

    while i < n:
        if pattern[j] == text[i]:
            i += 1
            j += 1
        elif j > 0:
            #Mismatch after some matches; skip matching using LPS
            j = lps[j - 1]
        else:
            #No match and no prior match to fall back on
            i += 1
        #When full pattern matched, return start index
        if j == m:
            return i - j
    #Pattern not found
    return -1

#Rabin-Karp Algorithm
def polynomial_hash(s, base=256, modulus=101):
    n = len(s)
    hash_val = 0
    for i, char in enumerate(s):
        #Compute base^(n-i-1) mod modulus efficiently
        power = pow(base, n - i - 1, modulus)
        hash_val = (hash_val + ord(char) * power) % modulus
    return hash_val

def rabin_karp_search(text, pattern):
    #If pattern is empty, return match at index 0
    if not pattern:
        return 0
    #If pattern longer than text, no match possible
    if len(pattern) > len(text):
        return -1
        
    m = len(pattern)
    n = len(text)
    base = 256
    modulus = 101

    #Precompute hash for pattern and first window of text
    pattern_hash = polynomial_hash(pattern, base, modulus)
    window_hash = polynomial_hash(text[:m], base, modulus)

    h = pow(base, m - 1, modulus)

    for i in range(n - m + 1):
        #Check if hash values match
        if pattern_hash == window_hash:
            #Confirm with direct string comparison
            if text[i:i + m] == pattern:
                return i
        #Update rolling hash for next window
        if i < n - m:
            #Remove leading character and add trailing character
            window_hash = (window_hash - ord(text[i]) * h) % modulus
            window_hash = (window_hash * base + ord(text[i + m])) % modulus
            if window_hash < 0:
                window_hash += modulus
    #Pattern not found
    return -1

#Helper Functions: Load Text Data
def read_text_file_1():
    with open('text_1.txt', 'r', encoding='utf-8') as f:
        return f.read()

def read_text_file_2():
    with open('text_2.txt', 'r', encoding='utf-8') as f:
        return f.read()

#Configuration: Define Test Cases
#Real pattern expected to exist in text_1.txt
EXISTED_PATTERN_TEXT1 = "інвертований список» (або «інвертований розгорнутий список»)"
#Real pattern expected to exist in text_2.txt
EXISTED_PATTERN_TEXT2 = "інтерполяційний пошук"
#Pattern assumed not to exist in either text
RANDOM_PATTERN = "Декартове дерево"

#Define test cases as explicit (name, text, pattern) tuples
test_cases = [
    ("Text 1: pattern NOT found", read_text_file_1(), RANDOM_PATTERN),
    ("Text 1: pattern FOUND",     read_text_file_1(), EXISTED_PATTERN_TEXT1),
    ("Text 2: pattern FOUND",     read_text_file_2(), EXISTED_PATTERN_TEXT2),
    ("Text 2: pattern NOT found", read_text_file_2(), RANDOM_PATTERN),
]

#Initialize dictionary to store timing results for each test case
results = {name: [] for name, _, _ in test_cases}

#Benchmarking: Measure Execution Time
#Run performance tests for each (name, text, pattern) combination
for test_name, text_content, search_pattern in test_cases:
    #Print current test case for progress tracking
    print(f"Benchmarking: {test_name}")
    #Measure Boyer-Moore execution time (5 runs)
    t_bm = timeit.timeit(lambda: boyer_moore_search(text_content, search_pattern), number=5)  # pylint: disable=cell-var-from-loop
    results[test_name].append(t_bm)
    #Measure KMP execution time (5 runs)
    t_kmp = timeit.timeit(lambda: kmp_search(text_content, search_pattern), number=5)  # pylint: disable=cell-var-from-loop
    results[test_name].append(t_kmp)
    #Measure Rabin-Karp execution time (5 runs)
    t_rk = timeit.timeit(lambda: rabin_karp_search(text_content, search_pattern), number=5)  # pylint: disable=cell-var-from-loop
    results[test_name].append(t_rk)

#Visualization: Plot Results
#Extract test case names for x-axis
patterns = [name for name, _, _ in test_cases]
x = np.arange(len(patterns))
width = 0.25  #Width of each individual bar

#Create bar chart
fig, ax = plt.subplots(figsize=(12, 7))

#Plot bars for each algorithm (offset horizontally for grouping)
bars1 = ax.bar(x - width, [results[p][0] for p in patterns], width, label='Boyer-Moore', color='#4CAF50')
bars2 = ax.bar(x,        [results[p][1] for p in patterns], width, label='KMP',           color='#2196F3')
bars3 = ax.bar(x + width, [results[p][2] for p in patterns], width, label='Rabin-Karp',    color='#FF9800')

#Label axes and title
ax.set_xlabel('Test Case')
ax.set_ylabel('Execution Time (seconds for 5 runs)')
ax.set_title('Substring Search Algorithm Performance Comparison')
ax.set_xticks(x)
ax.set_xticklabels(patterns, rotation=15, ha='right')
ax.legend()

#Add numeric labels on top of each bar for precise timing
def add_labels(bars):
    for bar in bars:
        height = bar.get_height()
        ax.annotate(f'{height:.5f}s',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 3),
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=8)

add_labels(bars1)
add_labels(bars2)
add_labels(bars3)

#Adjust layout to prevent label cutoff
fig.tight_layout()
#Display the plot
plt.show()

#Summary: Print Fastest Algorithm per Test Case
#Print header for summary
print("\n=== Summary (Time in seconds for 5 runs) ===")
for name in patterns:
    #Retrieve timing results for all three algorithms
    bm, kmp, rk = results[name]
    #Determine which algorithm was fastest
    fastest = min(bm, kmp, rk)
    if fastest == bm:
        winner = "Boyer-Moore"
    elif fastest == kmp:
        winner = "KMP"
    else:
        winner = "Rabin-Karp"
    #Print formatted result showing times and winner
    print(f"{name:35} | BM: {bm:.5f}, KMP: {kmp:.5f}, RK: {rk:.5f} → Fastest: {winner}")

