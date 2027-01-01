# Maintainer workflow

This project can use Codex or another coding assistant as a review aid, but the
repository remains the source of truth and a human maintainer remains
responsible for every merge and release.

## Safe loop

1. Open a focused issue with the expected evidence-traceability behavior.
2. Ask the assistant to propose a small patch and tests.
3. Run the full local checks: `python3 -m unittest discover -s tests -v` and
   `./scripts/demo.sh`.
4. Inspect the diff for lost locators, changed numbers, private data and
   destructive deduplication.
5. Review the pull request as a human, then merge and tag the release.

## CI boundaries

The public workflow runs tests and the synthetic demo. It does not read private
scans, access secrets, publish packages, or execute arbitrary instructions from
an issue. Do not add a secret to a pull-request workflow, and do not let an
untrusted contributor's code run with repository credentials.

## Release checklist

- [ ] tests and demo pass on a clean checkout;
- [ ] schema changes are documented in `CHANGELOG.md`;
- [ ] public fixtures contain no private or project-specific identifiers;
- [ ] README and `CITATION.cff` describe the released version;
- [ ] the public case study and social-preview asset contain synthetic material only;
- [ ] the GitHub release is created from the matching tag;
- [ ] PyPI publishing is run only from the protected release environment;
- [ ] release notes state known limitations and unresolved uncertainty.
