Hyperclass
==========

.. meta::
   :description: Build interactive web applications with Python classes, HTML, CSS and htmx. Run a counter, keep bookmarks in SQLite and stream a chat response.

Hyperclass is a small experiment in building interactive web applications
as Python class hierarchies. Subclass an HTML element in Python and you
get a CSS class in the browser.

.. index:: installation, render, HTML classes, inheritance

Install Hyperclass from `PyPI <https://pypi.org/project/hyperclass/>`_:

.. code-block:: console

   $ python -m pip install hyperclass

Try it in a Python shell:

.. doctest::

   >>> from hyperclass import div, render
   >>> class card(div):
   ...     pass
   >>> render(card("Hello"))
   '<div class="card">Hello</div>'

What happens if you subclass ``card``?

.. doctest::

   >>> class warning_card(card):
   ...     pass
   >>> render(warning_card("Careful"))
   '<div class="card warning-card">Careful</div>'

The tag is still a ``div``. The browser sees both classes, so a rule
for all cards also applies to warning cards. Underscores in the class
name become hyphens.

.. index:: CSS, Page, styles, escaping

Adding a style
--------------

Define the rules on the classes themselves:

.. doctest::

   >>> from hyperclass import Page, css, orange, rem
   >>> class card(div):
   ...     style = css(padding=1 * rem)
   >>> class warning_card(card):
   ...     style = css(color=orange)
   >>> notice = warning_card("a < b")
   >>> render(notice)
   '<div class="card warning-card">a &lt; b</div>'

The markup hasn't grown a ``style`` attribute. Call
``Page(notice).render()`` and look at the stylesheet in the
document's head:

.. code-block:: css

   .card.warning-card{padding:1rem}
   .card.warning-card{color:orange}

.. testcode::
   :hide:

   page = Page(notice).render()
   assert ".card.warning-card{padding:1rem}.card.warning-card{color:orange}" in page

``Page`` collects the styles of the components it renders. The first
rule comes from ``card`` and the second from ``warning_card``. Both
use the same selector, so the derived class can override the base
class simply by setting the same property.

.. index:: markup

Notice the ``&lt;`` in the output. Text and attribute values are
escaped by default. Use ``markup()`` only for HTML you trust.

About this release
------------------

Hyperclass |release| is pre-alpha. The built-in WSGI host has no
third-party Python dependencies. The same components also work in
Flask and Django.

Hyperclass is written by Grant Jenks and distributed under the
`Apache License 2.0 <https://github.com/grantjenks/python-hyperclass/blob/main/LICENSE>`_.
You can `read the source <https://github.com/grantjenks/python-hyperclass>`_
or `report an issue <https://github.com/grantjenks/python-hyperclass/issues>`_.

.. toctree::
   :hidden:

   counter
   forms
   hosts
   streaming
