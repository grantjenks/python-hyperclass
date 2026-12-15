Routes and Forms
================

.. index:: bookmarks, SQLite

For a collection of bookmarks, you'd like to come back tomorrow and
find what you saved today. The bookmark example stores the links in
SQLite. To run it, clone the repository and start the server from the
top of the checkout:

.. code-block:: console

   $ git clone https://github.com/grantjenks/python-hyperclass
   $ cd python-hyperclass
   $ python -m hyperclass examples.bookmarks:app

Open `the inbox <http://127.0.0.1:8000/>`_, add a link and restart
the server. The link is still there in ``bookmarks.db``.

.. index:: URLs, path parameters, selectors, id

A URL for each bookmark
-----------------------

The `bookmark application <https://github.com/grantjenks/python-hyperclass/blob/main/examples/bookmarks.py>`_
uses an integer key for each row. Here's a smaller example that
just displays the key:

.. doctest::

   >>> from hyperclass import App, get, id, render, span
   >>> class Bookmarks(App):
   ...     @get("/bookmarks/<int:bookmark_id>")
   ...     def show(self, request, bookmark_id):
   ...         return span(str(bookmark_id),
   ...                     id=id.bookmark[bookmark_id])

The route works in both directions. A request for ``/bookmarks/42``
passes the integer 42 to ``show``. Given the key, you can ask the
method for the URL:

.. doctest::

   >>> url = Bookmarks.show.url(bookmark_id=42)
   >>> str(url)
   '/bookmarks/42'
   >>> render(Bookmarks().show(None, 42))
   '<span id="bookmark-42">42</span>'
   >>> id.bookmark[42].selector
   '#bookmark-42'

The same ``id`` object supplies the HTML attribute and the CSS
selector. You don't have to remember which one needs the ``#``.

.. index:: dataclasses, form binding, name, Values

Saving a bookmark
-----------------

The browser submits a set of named fields. A dataclass describes
the fields the handler expects. Try binding the form values to a
bookmark without starting a server:

.. doctest::

   >>> from dataclasses import dataclass
   >>> from hyperclass import Values, input, name
   >>> @dataclass(frozen=True)
   ... class NewBookmark:
   ...     url: str
   ...     title: str = ""
   >>> render(input(name=name.url))
   '<input name="url">'
   >>> values = Values({"url": ["https://python.org/"]})
   >>> values.bind(NewBookmark)
   NewBookmark(url='https://python.org/', title='')

The missing title takes its default value. The URL has no default.
Omit it and the application returns ``400 Bad Request``.

Here's the handler in the application:

.. literalinclude:: ../examples/bookmarks.py
   :start-at: @post("/bookmarks")
   :end-before: @get("/bookmarks")
   :dedent: 4

The annotation ``form: NewBookmark`` asks Hyperclass to do the
conversion before it calls ``create``. A string can pass that check
and still be a bad URL. The store checks the URL itself, and the
handler returns the form with an error and status 422.
