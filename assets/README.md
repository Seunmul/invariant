# Workflow diagrams

Scalable Vector Graphics (SVG) files are the editable source; Portable Network Graphics (PNG) files are rendered for reliable
README display. Both language variants use the same workflow.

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

## Document dependency graph

The document graph derives from Markdown front matter; do not edit the DOT
(Graphviz graph source) or PNG manually. Render with Graphviz 2.42.4:

```sh
python3 scripts/generate_document_index.py --render
python3 scripts/generate_document_index.py --check --render
```
