**Q. How does an LLM produce an answer, and why can it be confidently wrong?**

A. An LLM generates an answer by predicting the next likely token, appending it, 
and repeating until the output is complete. It can be confidently wrong because it predicts likely text, not true text, and it doesn't check facts.

**Q. Why would a model give a different answer to the same prompt?**

A. The same prompt can give different answers because the model samples from a probability spread. 
When many tokens are plausible, different ones get picked on different runs.
