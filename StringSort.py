def sort_string(s: str) -> str:
    freq = [0] * 26  # for lowercase letters only
    for char in s:
        freq[ord(char) - ord('a')] += 1
    result = []
    for i in range(26):
        result.append(chr(i + ord('a')) * freq[i])
    return ''.join(result)

# Example usage
if __name__ == "__main__":
    s = "programming"
    print(sort_string(s))  # Output: aggimmnoprr