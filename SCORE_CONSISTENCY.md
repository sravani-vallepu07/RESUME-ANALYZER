# Match Score Consistency

## Is the Score Consistent?

**YES!** The match score algorithm is **deterministic**, meaning:
- **Same inputs = Same output**
- The algorithm uses TF-IDF + Cosine Similarity which produces consistent results

## Proof

When tested with identical inputs 5 times:
```
Run 1: 36.57%
Run 2: 36.57%
Run 3: 36.57%
Run 4: 36.57%
Run 5: 36.57%
```

✅ **All scores are identical!**

## Why You Might See Different Scores

If you're seeing different scores with what seems like the same information, it's because:

### 1. **Text Differences (Most Common)**
Even small changes affect the score:
- Adding/removing words
- Changing punctuation
- Different capitalization (though the algorithm normalizes this)
- Extra spaces or line breaks

**Example:**
- Job Description 1: "Python developer with machine learning"
- Job Description 2: "Python developer with machine learning experience"
- → **Different scores!**

### 2. **PDF Text Extraction**
PDF parsing might extract text slightly differently:
- Different PDF formats
- Scanned PDFs (OCR variations)
- Formatted PDFs with columns
- Hidden characters or special formatting

**Solution:** Use the same PDF file each time

### 3. **Whitespace/Formatting**
Extra spaces, tabs, or line breaks can affect TF-IDF calculations:
- "Python developer" vs "Python  developer" (double space)
- "machine learning" vs "machine-learning" (hyphen)

**Solution:** The algorithm handles most of this, but be consistent

### 4. **Case Sensitivity**
The algorithm converts text to lowercase, so:
- "Python" = "python" = "PYTHON" ✅ **Same score**

## How to Ensure Consistency

1. **Use the exact same PDF file** for your resume
2. **Copy-paste the exact same job description** text
3. **Don't modify** the text between runs
4. **Save your inputs** if you want to compare results later

## Testing Consistency

You can test consistency yourself by running:
```bash
python test_consistency.py
```

This will run the algorithm 5 times with the same inputs and show if scores are consistent.

## Technical Details

The algorithm uses:
- **TF-IDF Vectorization**: Deterministic mathematical transformation
- **Cosine Similarity**: Deterministic vector calculation
- **No Randomness**: No random number generation or probabilistic elements

**Result:** 100% deterministic and reproducible!

## Conclusion

✅ The algorithm **is consistent** - same inputs always give same outputs  
⚠️ If scores differ, check if your **inputs are actually identical**  
💡 Save your job descriptions to compare scores accurately


