import nox


@nox.session
def tests(session):
    session.install(".[flask,django]", "pytest")
    session.run("pytest", "--ignore=tests/browser")


@nox.session
def browser(session):
    session.install(".[flask,django]", "pytest", "pytest-playwright")
    session.run("playwright", "install", "--with-deps", "chromium")
    session.run(
        "pytest",
        "tests/browser",
        "--browser=chromium",
        "--tracing=retain-on-failure",
    )


@nox.session
def docs(session):
    session.install("sphinx==8.2.3", "gjtheme==1.1.0")
    for builder in ("doctest", "html"):
        session.run(
            "sphinx-build",
            "-E",
            "-W",
            "-b",
            builder,
            "-d",
            f"docs/_build/trees-{builder}",
            "docs",
            f"docs/_build/{builder}",
        )
