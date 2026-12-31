"""Render the shared questions and course policies for standalone slide previews."""

import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory


slides = Path(os.environ.get("QUARTO_PROJECT_DIR", Path.cwd()))
course = slides.parent
pages = course / "classlib/classlib/quarto/pages"
output = slides / "_site"
quarto = Path(os.environ.get("QUARTO_BIN_PATH", "")) / "quarto"


def render_html(preview, name):
    subprocess.run(
        [quarto, "render", f"{name}.qmd", "-M", "toc:true", "--quiet"],
        cwd=preview,
        check=True,
    )
    assets = f"{name}_files"
    shutil.copytree(preview / assets, output / assets, dirs_exist_ok=True)
    shutil.copyfile(preview / f"{name}.html", output / f"{name}.html")


if output.is_dir():
    with TemporaryDirectory() as directory:
        preview = Path(directory)
        shutil.copyfile(pages / "stats-qs.qmd", preview / "stats-qs.qmd")
        header = Path("statqs/_stats-questions-head.html")
        (preview / header.parent).mkdir()
        # A deck may have no other references to these files. Copy the pinned
        # versions even when an older slide output already exists.
        for asset in ("css/stats-questions.css", "js/stats-questions.js"):
            relative = Path("classlib/classlib/quarto") / asset
            destination = output / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(course / relative, destination)
        (preview / header).write_text(
            (pages / header).read_text().replace('="/classlib/', '="classlib/')
        )
        render_html(preview, "stats-qs")

        # The slide preview has no course navigation or sibling website pages.
        shutil.copyfile(course / "course-metadata.yml", preview / "course-metadata.yml")
        homepage = "{{< meta course_homepage >}}"
        source = (course / "pages/policies.qmd").read_text()
        source = source.replace("---\n", "---\nmetadata-files: [course-metadata.yml]\n", 1)
        source = source.replace("../index.qmd", homepage + "index.html")
        source = source.replace("](homework.qmd)", f"]({homepage}pages/homework.html)")
        source = source.replace("](notebooks.qmd)", f"]({homepage}pages/notebooks.html)")
        source = source.replace("](../slides/", "](")
        (preview / "policies.qmd").write_text(source)
        render_html(preview, "policies")
