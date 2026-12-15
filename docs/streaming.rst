Streaming Responses
===================

.. index:: streaming, stream, event, server-sent events, SSE

The counter sends one response for each click. A chat application
can keep one response open and send pieces of a reply as they become
available.

A handler can return ``stream()`` with an iterable of elements.
Inspect the text of two server-sent events in a Python shell:

.. doctest::

   >>> from hyperclass import event, span, stream
   >>> reply = stream([span("One"), event(span("Two"), name="done")])
   >>> for chunk in reply.iter_text():
   ...     print(chunk, end="")
   data: <span>One</span>
   <BLANKLINE>
   event: done
   data: <span>Two</span>
   <BLANKLINE>

The blank line ends each event. For a long reply, pass a generator
instead of a list. The host can send the first event before the
generator has computed the second.

.. index:: partial, outer_morph, chat, hx.post

Updating a message
------------------

Suppose the page already contains a ``span`` with the ID
``message-42``. Use a partial response to update it twice:

.. testcode::

   from hyperclass import id, outer_morph, partial, span, stream

   def updates():
       target = id.message[42]
       for text in ("Good", "Good morning"):
           yield partial(
               span(text, id=target),
               hx_target=target.selector,
               hx_swap=outer_morph,
           )

   reply = stream(updates())

.. testcode::
   :hide:

   first, second = reply.iter_text()
   assert 'hx-target="#message-42"' in first
   assert 'hx-swap="outerMorph"' in second
   assert '>Good</span>' in first
   assert '>Good morning</span>' in second

Return ``reply`` from the handler. On the form that calls it,
set ``stream=True`` in ``hx.post()``. Hyperclass includes the htmx
4 SSE extension on the page. Each update targets the same element,
so the reader sees “Good” change to “Good morning”.

Trying the chat application
---------------------------

From the repository root, run:

.. code-block:: console

   $ python -m hyperclass examples.chat:app

Open `the chat <http://127.0.0.1:8000/>`_, send a message and stop
the reply halfway through. Try regenerating the answer. The example
uses a local generator and saves conversations in ``chat.db``.
You don't need an API key.

There's a subtlety in the `chat example <https://github.com/grantjenks/python-hyperclass/blob/main/examples/chat.py>`_.
A second request can stop a reply while the first is still running.
Each time you regenerate a reply, the application increments a
generation number. A late chunk from the old generator can't overwrite
the new answer, even though both replies have the same message ID.
