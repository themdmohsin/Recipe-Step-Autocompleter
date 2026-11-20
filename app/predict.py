from pathlib import Path

from .model import RecipeModel


def load_model():
    with Path(__file__).with_name("corpus.txt").open(encoding="utf-8") as source:
        return RecipeModel(source)


def suggest(model, prefix, limit=3):
    if limit < 1:
        raise ValueError("Suggestion count must be positive.")
    scores = model.distribution(prefix)
    return sorted(scores, key=lambda word: (-scores[word], word))[:limit]
