# Contributing

The project is early research software. Contributions should preserve source traceability and should not turn uncertain handwriting into confirmed data.

Before opening a pull request:

1. run `python3 -m unittest discover -s tests -v`;
2. add a test for changed behavior;
3. keep examples synthetic or clearly licensed;
4. run `./scripts/demo.sh`;
5. explain any change to the evidence schema in `CHANGELOG.md`.

Pull requests that remove source locators, merge uncertain readings into confirmed values, or silently change historical numbers will not be accepted.
