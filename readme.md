# Substring Search Algorithms Comparison: Boyer-Moore vs KMP vs Rabin-Karp

## Methodology
- **Text Sources**:`text_1.txt`, `text_2.txt`
- **Pattern Types**:
  - **Existing**: `"інвертований список» (або «інвертований розгорнутий список»)"`, `"інтерполяційний пошук"`
  - **Non-existing**: `"Декартове дерево"`
- **Test Cases**:  
  - Text 1: pattern FOUND  
  - Text 1: pattern NOT found  
  - Text 2: pattern FOUND  
  - Text 2: pattern NOT found  
- **Timing**: Measured using Python’s `timeit` module (5 runs per test)
- **Visualization**: Results plotted with `matplotlib`

## Key Observation  
Shown in the generated bar chart. For text with 5 runs per test:

| Algorithm       | Pattern FOUND (avg) | Pattern NOT FOUND (avg)  |
| **Boyer-Moore** | ~0.00184 s          | ~0.00315 s               |
| **KMP**         | ~0.01615 s          | ~0.01864 s               |
| **Rabin-Karp**  | ~0.035705 s         | ~0.07059 s               |


## Highlights
- **Boyer-Moore** is significantly faster when the pattern **is not found**.
- **KMP** shows stable, predictable performance regardless of match outcome.
- **Rabin-Karp** is the slowest in practice due to hash computation overhead and the need for character-by-character verification on hash collisions.

## Conclusion  
Based on empirical testing using text documents, the performance of substring search algorithms varies significantly depending on pattern presence and text structure:

- **Boyer-Moore**  
  Consistently outperforms other algorithms—especially when the pattern is **not found** due to its ability to skip large portions of the text using the bad-character heuristic. This makes it the most efficient choice for typical search scenarios in natural language processing.

- **KMP**  
  Provides stable, predictable performance with a guaranteed **O(n)** time complexity regardless of input. It excels in contexts where worst-case behavior must be avoided or when searching for patterns with high self-similarity. However, it does not exploit existing structure in the text for speedups.

- **Rabin-Karp**  
  Demonstrates the highest runtime overhead in single-pattern searches due to hash computation and collision verification, making it the least efficient option for this use case—despite its theoretical elegance.

**Recommendation**:  
For general-purpose substring search in real-world text, **Boyer-Moore** is the optimal choice. Use **KMP** only when strict worst-case guarantees are required, and reserve **Rabin-Karp** for multi-pattern or specialized applications where its rolling-hash mechanism can be leveraged more effectively.