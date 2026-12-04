# Diagram sources and rendering

Scalable Vector Graphics (SVG) is editable source; Portable Network Graphics
(PNG) ensures README rendering. Both languages share one workflow.

## Engineering workflow

Render from the repository root with Inkscape 1.4 and Noto Sans CJK KR
(Chinese, Japanese and Korean font):

```sh
for language in en ko; do
    inkscape "assets/engineering-workflow-${language}.svg" \
        --export-type=png \
        --export-filename="assets/engineering-workflow-${language}.png" \
        --export-width=1620
done
```

Verify that rendering reproduces the committed PNG files:

```sh
git diff --exit-code -- assets/engineering-workflow-en.png assets/engineering-workflow-ko.png
```

Nonzero exit: inspect differences; commit intended changes.

## Document dependency graph

The document graph derives from Markdown front matter; do not edit the DOT
(Graphviz graph source) or PNG manually. Render with Graphviz 2.42.4:

```sh
python3 scripts/generate_document_index.py --render
python3 scripts/generate_document_index.py --check --render
```
