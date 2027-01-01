# Convert reStructuredText to MyST

Convert the whole page in one task. Write the `.md` file, delete the `.rst` file, and change every `toctree` and link that names it. Do not change the wording at the same time, so that the review can compare the two.

| reStructuredText | MyST Markdown |
|---|---|
| `.. _my-label:` | `(my-label)=` |
| `` :ref:`my-label` `` | `[](my-label)` |
| `` :ref:`Text <my-label>` `` | `[Text](my-label)` |
| `` :doc:`page` `` | `[](page.md)` |
| `` :doc:`Text <page>` `` | `[Text](page.md)` |
| `.. toctree::` and its options | ```` ```{toctree} ```` and the same `:option:` lines |
| `.. note::` and similar | ```` ```{note} ```` |
| `.. image::`, `.. figure::` | ```` ```{image} ````, ```` ```{figure} ```` |
| `.. code-block:: python` | ```` ```python ```` |
| `.. raw:: html` | ```` ```{raw} html ```` |
| `:orphan:` on the first line | `orphan: true` in the front matter |
| `` `text <address>`_ `` | `[text](address)` |
| ` ``code`` ` | `` `code` `` |
| Underlined headings | `#`, `##`, `###` |

Then build and compare the page with the old one: headings, tables, images, notes and links. Keep the labels, because other pages may use them.
