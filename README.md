# Hindi Short Script Helper

A local, dependency-free CLI for estimating voiceover duration and identifying long sentences in Hindi and Hinglish scripts. Use Python 3.11 or newer (CI matrix: 3.11 and 3.13).

## Usage

```sh
python script_helper.py script.txt
python script_helper.py script.txt --wpm 150 --json
```

Use a UTF-8 text file. The default speaking pace is 130 words per minute; adjust it to your actual narration speed. The CLI returns word counts, estimated duration, sentence counts, long sentences and first-sentence length.

## Limitations and privacy

Counts are whitespace-based and sentence boundaries use punctuation heuristics. This is not an AI assessment of hook quality, emotional impact or factual accuracy. Timing is approximate. Scripts are processed locally with no account, network access or API credentials.

## Tests

```sh
python -m unittest discover -s tests -v
```

## Contributing

Open an issue with a reproducible example. Include tests for behavior changes. Do not submit private scripts or credentials.

## License

See [LICENSE](LICENSE).
