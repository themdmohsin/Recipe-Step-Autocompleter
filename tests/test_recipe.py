import unittest

from app.model import RecipeModel
from app.predict import load_model, suggest
from app.text import tokenize


class RecipeTests(unittest.TestCase):
    def test_tokenize(self):
        self.assertEqual(tokenize("Bake, at 180!"), ["bake", "at", "180"])

    def test_smoothing(self):
        model = RecipeModel(["add salt", "add pepper", "add salt"])
        scores = model.distribution("add")
        self.assertEqual(scores["salt"], 3 / 6)
        self.assertAlmostEqual(sum(scores.values()), 1)

    def test_backoff(self):
        model = RecipeModel(["add salt", "add salt", "mix well"])
        self.assertEqual(suggest(model, "slowly add", 1), ["salt"])
        self.assertEqual(suggest(model, "unknown", 1), ["add"])

    def test_recipe_context(self):
        self.assertEqual(suggest(load_model(), "Preheat the", 1), ["oven"])

    def test_start(self):
        self.assertEqual(suggest(RecipeModel(["mix well"]), "", 1), ["mix"])
