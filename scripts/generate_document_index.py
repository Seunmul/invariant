"""Generate a document index and dependency graph from Markdown front matter."""

import argparse
import json
import subprocess
import sys
from pathlib import Path

from check import REQUIRED_FIELDS, read_metadata


def collect_documents(root: Path) -> list[dict]:
    """Index authoritative documents, excluding templates and README files."""
    documents = {}
    for folder in ("docs", "standards", ".invariant/standards"):
        for path in sorted((root / folder).rglob("*.md")):
            if path.name == "README.md" or path.is_symlink():
                continue
            metadata = read_metadata(path.read_text(encoding="utf-8"))
            if not metadata:
                continue
            relative = path.relative_to(root).as_posix()
            if missing := REQUIRED_FIELDS - metadata.keys():
                raise ValueError(f"{relative}: missing fields: {', '.join(sorted(missing))}")
            doc_id = metadata["id"]
            if doc_id in documents:
                raise ValueError(f"{relative}: duplicate document ID {doc_id}")
            try:
                dependencies = json.loads(metadata.get("depends_on", "[]"))
                revision = int(metadata["revision"])
            except ValueError as error:
                raise ValueError(f"{relative}: invalid depends_on or revision") from error
            if (
                not isinstance(dependencies, list)
                or any(not isinstance(item, str) or not item for item in dependencies)
                or len(set(dependencies)) != len(dependencies)
            ):
                raise ValueError(f"{relative}: depends_on must be an array of unique document IDs")
            documents[doc_id] = {
                "id": doc_id,
                "title": metadata["title"],
                "status": metadata["status"],
                "revision": revision,
                "scope": metadata["scope"],
                "path": relative,
                "depends_on": sorted(dependencies),
            }
    return [documents[key] for key in sorted(documents)]


def validate_dependencies(documents: list[dict]) -> None:
    """Reject missing references, self-dependencies and dependency cycles."""
    graph = {document["id"]: document["depends_on"] for document in documents}
    for doc_id, dependencies in graph.items():
        for dependency in dependencies:
            if dependency == doc_id:
                raise ValueError(f"{doc_id}: self-dependency")
            if dependency not in graph:
                raise ValueError(f"{doc_id}: unknown dependency {dependency}")

    visited = set()
    active = set()

    def visit(doc_id: str) -> None:
        if doc_id in active:
            raise ValueError(f"Dependency cycle involving {doc_id}")
        if doc_id in visited:
            return
        active.add(doc_id)
        for dependency in graph[doc_id]:
            visit(dependency)
        active.remove(doc_id)
        visited.add(doc_id)

    for doc_id in graph:
        visit(doc_id)


def document_graph(documents: list[dict]) -> str:
    """Render DOT with arrows from prerequisite to dependent document."""
    standards_only = bool(documents) and all(
        document["path"].startswith(("standards/", ".invariant/standards/"))
        for document in documents
    )
    title = (
        "Engineering standards dependency graph"
        if standards_only
        else "Engineering document dependency graph"
    )
    lines = [
        "digraph document_dependencies {",
        '  graph [rankdir=TB, bgcolor="#f8fafc", pad=0.25, nodesep=0.40, ranksep=0.65, dpi=144];',
        f'  graph [labelloc=t, label="{title}", fontname="Noto Sans CJK KR Bold",'
        ' fontsize=19, fontcolor="#172239"];',
        '  node [shape=box, style="rounded,filled", color="#94a3b8", fillcolor="#ffffff",',
        '        fontname="Noto Sans CJK KR", fontsize=12, fontcolor="#172239", margin="0.20,0.12"];',
        '  edge [color="#52647a", arrowsize=0.75, penwidth=1.3];',
    ]
    for document in documents:
        doc_id = json.dumps(document["id"], ensure_ascii=False)
        label = json.dumps(f"{document['id']}\n{document['title']}", ensure_ascii=False)
        lines.append(f"  {doc_id} [label={label}];")
    for document in documents:
        for dependency in document["depends_on"]:
            source = json.dumps(dependency, ensure_ascii=False)
            target = json.dumps(document["id"], ensure_ascii=False)
            lines.append(f"  {source} -> {target};")
    lines.extend(
        [
            "  subgraph cluster_legend {",
            '    graph [rank=sink, style="rounded,filled", color="#dbe3ec", fillcolor="#ffffff",',
            '           labelloc=b, fontname="Noto Sans CJK KR", fontsize=11, fontcolor="#334155",',
            '           label="Legend: rounded box = document (identifier and title)\\n'
            "Solid gray arrow = required by. Graph reads top-to-bottom.\\n"
            'Background and colors: decorative."];',
            '    __legend_prerequisite [label="Prerequisite\\ndocument"];',
            '    __legend_dependent [label="Dependent\\ndocument"];',
            "    { rank=same; __legend_prerequisite; __legend_dependent; }",
            '    __legend_prerequisite -> __legend_dependent [label=" required by",',
            '        fontname="Noto Sans CJK KR", fontsize=10, fontcolor="#334155"];',
            "  }",
        ]
    )
    if documents:
        last = json.dumps(documents[-1]["id"], ensure_ascii=False)
        lines.append(f"  {last} -> __legend_prerequisite [style=invis];")
    return "\n".join([*lines, "}", ""])


def generate(root: Path, check_only: bool, render: bool) -> int:
    if not root.is_dir():
        raise ValueError("Root must be an existing project directory")
    documents = collect_documents(root)
    validate_dependencies(documents)
    index = json.dumps({"schema_version": 1, "documents": documents}, indent=2, ensure_ascii=False)
    dot = document_graph(documents)
    outputs = {
        root / ".index.json": (index + "\n").encode(),
        root / "assets/document-graph.dot": dot.encode(),
    }
    if render:
        result = subprocess.run(
            ["dot", "-Tpng"], input=dot.encode(), capture_output=True, check=True
        )
        outputs[root / "assets/document-graph.png"] = result.stdout
    if check_only:
        stale = [
            path
            for path, content in outputs.items()
            if not path.is_file() or path.read_bytes() != content
        ]
        for path in stale:
            print(f"STALE {path.relative_to(root)}", file=sys.stderr)
        return 1 if stale else 0
    for path, content in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
        print(f"WRITE {path.relative_to(root)}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument(
        "--check", action="store_true", help="check generated files without writing"
    )
    parser.add_argument(
        "--render", action="store_true", help="also render or check PNG using Graphviz"
    )
    args = parser.parse_args()
    try:
        return generate(args.root.resolve(), args.check, args.render)
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        print(f"Document index: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
