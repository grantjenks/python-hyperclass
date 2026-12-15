A Counter
=========

.. index:: counter, command line, App, htmx

Start with a page that displays a number and a button. Click the
button and the number goes up by one. Where should the number live?

For this example it's in a hidden field right next to the button.
Open two tabs and you have two independent counters.

Running the example
-------------------

Save :download:`counter.py <../examples/counter.py>` in an empty
directory. With Hyperclass installed, run the following command
from that directory:

.. code-block:: console

   $ python -m hyperclass counter:app

Open `http://127.0.0.1:8000/ <http://127.0.0.1:8000/>`_ and click
**+1**. The command imports ``counter.py`` and serves the object
named ``app``. Use Ctrl-C to stop the development server.

.. index:: get, post, routes, hidden fields

Two requests
------------

Here's the end of the file:

.. literalinclude:: ../examples/counter.py
   :start-at: class counter_app
   :end-at: app = counter_app

The first time you visit the page, the browser sends a ``GET``
request for ``/``. The ``index`` method returns a counter that
displays zero. A click sends a ``POST`` request to ``/counter``.
The ``increment`` method reads the value, adds one and returns
another counter.

The two methods return the same kind of object. For a normal browser
request, Hyperclass wraps it in a page. For an htmx request, it sends
the fragment to update.

.. index:: content, closest, outer_morph

One component
-------------

Here's the class that both methods use:

.. literalinclude:: ../examples/counter.py
   :start-at: class counter(card)
   :end-before: class counter_app

.. testcode::
   :hide:

   from examples.counter import counter
   from hyperclass import render
   html = render(counter(10))
   assert 'hx-post="/counter"' in html
   assert 'hx-target="closest .counter"' in html
   assert 'name="value" value="10"' in html

The ``content`` method yields two children: the number you see in
the ``output`` element and a form containing a second copy of that
number. When you click **+1**, the form submits the hidden copy.

The argument to ``hx.post`` is the Python method that handles the
request. ``closest(counter)`` selects the enclosing counter, and
``outer_morph`` tells htmx to update that whole element. Replacing
only the output would leave the old value in the hidden field.
You'd click **+1** over and over and still get one.

Try changing the initial value to 10. Restart the server and reload
the page. The first click now sends ``value=10``, even though the
server never saved 10 anywhere. A visitor can change that field too,
so don't use it to keep a score you need to trust.
