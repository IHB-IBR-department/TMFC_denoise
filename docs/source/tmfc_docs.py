"""HTML presentation of the workflow and the nine existing folder examples."""
import re
from html import escape
from docutils import nodes


def add_workflow(app, name, source):
    if name == "index" and app.builder.format == "html":
        source[0] = source[0].replace("\n   introduction\n",
                                     "\n   Workflow <workflow>\n   introduction\n", 1)


def folder_view(source):
    """Reuse the plain-text tree that is printed in the manual."""
    rows = []
    step = 4 if "├──" in source else 3
    for line in source.splitlines():
        if not line.strip():
            continue
        left, *desc = re.split(r"\s*<-+\s*|\s+#\s+", line.rstrip(), maxsplit=1)
        label = left.lstrip(" │├└─").strip()
        depth = round((len(left) - len(left.lstrip(" │├└─"))) / step)
        note = desc[0].strip() if desc else ""
        number = re.search(r"\((\d)\)$", note)
        if number:
            note = note[:number.start()]
        note = note.strip().replace("](", "] (").replace("[", "").replace("]", "")
        kind = "action" if number else "change" if "Needs to be changed" in note else "output" if note == "Output folder" else "info"
        badge = f'<b>{number[1]}</b>' if number else ""
        icon = "folder" if label.split(" ")[0].endswith("/") else "file"
        if label.startswith("•"):
            label = label[1:].strip()
            icon = "item"
        rows.append(f'<li class="fs-{kind}" style="--level:{depth}">'
                    f'<span class="fs-label fs-{icon}">{escape(label)}</span>'
                    f'<span class="fs-hint">{badge}{escape(note)}</span></li>')
    return '<ul class="fs-tree" aria-label="Folder structure">' + "".join(rows) + '</ul>'


def format_folders(app, doctree, name):
    if app.builder.format != "html" or name not in {"select_anat", "select_func", "select_subjects"}:
        return
    for block in list(doctree.findall(nodes.literal_block)):
        value = block.astext()
        if value.startswith("project/") and "├" in value:
            block.replace_self(nodes.raw("", folder_view(value), format="html"))


def setup(app):
    app.connect("source-read", add_workflow)
    app.connect("doctree-resolved", format_folders)
    return {"version": "1.0", "parallel_read_safe": True, "parallel_write_safe": True}
