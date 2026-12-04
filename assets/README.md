# Workflow diagrams

The SVG files are the editable source; PNG files are rendered for reliable
README display. Both language variants use the same workflow.

Render from the repository root with Inkscape 1.4 and Noto Sans CJK KR:

```sh
for language in en ko; do
    inkscape "assets/engineering-workflow-${language}.svg" \
        --export-type=png \
        --export-filename="assets/engineering-workflow-${language}.png" \
        --export-width=1620
done
```
