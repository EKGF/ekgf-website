# EKGF Website

Source of the [ekgf.org](https://ekgf.org) apex site, built with
[GraphArch](https://github.com/EKGF/grapharch) and served by GitHub
Pages.

## Layout

- `publication/` - the Markdown pages and assets of the site
- `.grapharch/grapharch.ttl` - the GraphArch publication definition
  (project `urn:ekgf:apex`, target `urn:ekgf:apex:site`)
- `scripts/test_apex_preview.py` - checks a built site (routes,
  navigation, core content)
- `scripts/test_grapharch_pages.py` - checks the repository Pages
  caller
- `Makefile` - the `apex-preview` target

## Preview locally

Install GraphArch (`brew install ekgf/tap/grapharch` or a release from
the GraphArch repository), then:

```sh
gmake apex-preview
python3 -I scripts/test_apex_preview.py output/apex/site
```

Use `GRAPHARCH=/path/to/grapharch` to select a specific binary.

## Publishing

See [DEPLOYMENT.md](DEPLOYMENT.md). In short: `EKGF/ekgf.github.io`
checks out this repository's `main`, builds it, and deploys it to
GitHub Pages under the custom domain `ekgf.org`.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
