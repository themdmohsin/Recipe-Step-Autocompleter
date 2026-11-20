from collections import Counter, defaultdict

from .text import tokenize


class RecipeModel:
    def __init__(self, lines):
        self.counts = defaultdict(Counter)
        for line in lines:
            history = ["<start>", "<start>"]
            for word in tokenize(line):
                for context in ((), tuple(history[-1:]), tuple(history[-2:])):
                    self.counts[context][word] += 1
                history.append(word)
        self.vocabulary = set(self.counts[()])
        if not self.vocabulary:
            raise ValueError("The corpus needs at least one word.")

    def distribution(self, prefix):
        history = ["<start>", "<start>", *tokenize(prefix)]
        for context in (tuple(history[-2:]), tuple(history[-1:]), ()):
            if context in self.counts:
                break
        counts = self.counts[context]
        denominator = counts.total() + len(self.vocabulary)
        return {word: (counts[word] + 1) / denominator for word in self.vocabulary}
