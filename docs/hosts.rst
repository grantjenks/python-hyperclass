Three Hosts
===========

.. index:: Lite, WSGI, BookmarkRoutes

The bookmark example has three applications but only one
``BookmarkRoutes`` class. Each application inherits from that class
first and a host second.

Lite
----

The built-in host is a WSGI application. The name ``App`` at the top
level of Hyperclass is an alias:

.. doctest::

   >>> from hyperclass import App
   >>> from hyperclass.lite import App as Lite
   >>> App is Lite
   True

Here's how the example combines the routes and the host:

.. literalinclude:: ../examples/bookmarks.py
   :start-at: class bookmarks(BookmarkRoutes, App):
   :end-at: pass

``python -m hyperclass examples.bookmarks:app`` starts a development
server. For deployment, point a WSGI server at the same ``app`` object.

.. index:: Flask, url_for

Flask
-----

Install the Flask extra and run the Flask version from the checkout:

.. code-block:: console

   $ python -m pip install "hyperclass[flask]"
   $ flask --app examples.bookmarks_flask run

The difference is the import:

.. literalinclude:: ../examples/bookmarks_flask.py
   :start-at: from hyperclass.flask import App
   :end-at: pass

This ``App`` subclasses ``flask.Flask``. Handlers receive Flask's
request and can return Flask responses. When a component renders a
handler's URL, the host calls ``url_for()``.

.. index:: Django, CSRF, reverse

Django
------

Install the Django extra:

.. code-block:: console

   $ python -m pip install "hyperclass[django]"

The `Django example <https://github.com/grantjenks/python-hyperclass/blob/main/examples/bookmarks_django.py>`_
imports ``App`` from ``hyperclass.django``. It exports a URL
configuration instead of starting a server. With the examples on
your Python path, add this route to a Django project's URLconf:

.. code-block:: python

   from django.urls import include, path

   urlpatterns = [
       path("inbox/", include("examples.bookmarks_django")),
   ]

Visit ``/inbox/``. The bookmark form now posts to
``/inbox/bookmarks``. The handler still declares ``/bookmarks``.
Django's ``reverse()`` supplies the prefix when the form renders.

Django handlers receive an ``HttpRequest`` and can return an
``HttpResponse``. Leave ``CsrfViewMiddleware`` enabled. Full
Hyperclass pages request a CSRF cookie and set the inherited
``X-CSRFToken`` header for htmx requests.

Native requests
---------------

The hosts differ in where they put the query string. Here's how the
bookmark example gets the query parameters without wrapping the
request:

.. literalinclude:: ../examples/bookmarks.py
   :start-at: def query_values(request)
   :end-at: return request.GET

For submitted form data, the dataclass annotation from the previous
page works on all three hosts.
