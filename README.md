[![Built with askThili](https://msrit.ask.thili.ai/api/v1/public/projects/gfrguc596s/badge.svg)](https://msrit.ask.thili.ai/b/gfrguc596s)
# Recipe Step Autocompleter

Predict the next word of a cooking instruction locally with Python 3.12. Run these commands from the project root. No API key or package installation is required.

```console
$ python -m app.cli "Preheat the" -k 1
oven
$ python -m app.cli
Enter a recipe step. Submit an empty line to quit.
> stir in
the, 180, a
```

Use -k to choose how many words to display. An empty line exits interactive mode.

## Model

Each line in app/corpus.txt is one original training instruction. Training lowercases text, removes punctuation and counts words following two-word and one-word contexts. Two start markers capture opening verbs. Prediction uses the longest observed suffix, falling back to overall word counts for unknown contexts. For a context with N observations and V vocabulary words, the probability of a word seen c times is (c + 1) / (N + V). Ties sort alphabetically. When a context has few observed successors, lower-ranked results can be unseen combinations.

Add one instruction per line to expand coverage. The CLI rebuilds counts on launch.

## Tests

Run `python -m unittest discover -s tests -v`. GitHub Actions runs the suite on pushes and pull requests.

## Explore the implementation

Start with the [application entry point](app/cli.py) to follow a request through the program. The automated examples cover [recipe](tests/test_recipe.py).
