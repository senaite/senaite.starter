Sample schema extender
======================

`content/sample.py` holds an example extender for samples. It is not
registered, but it has to import and order its field correctly once
an add-on registers it.

Running this test from the buildout directory::

    bin/test test_doctests -t SampleSchemaExtender

    >>> from senaite.starter.content import ExtStringField
    >>> from senaite.starter.content.sample import SampleSchemaExtender

The extender provides one field:

    >>> extender = SampleSchemaExtender(None)
    >>> [field.getName() for field in extender.getFields()]
    ['ProductionBatchNumber']
    >>> isinstance(extender.getFields()[0], ExtStringField)
    True

It is not registered as an adapter:

    >>> from archetypes.schemaextender.interfaces import ISchemaExtender
    >>> from zope.component import getGlobalSiteManager
    >>> gsm = getGlobalSiteManager()
    >>> [a for a in gsm.registeredAdapters()
    ...  if a.factory is SampleSchemaExtender]
    []

The field is moved right before the Batch field:

    >>> order = {"default": ["Client", "Contact", "Batch", "Remarks",
    ...                      "ProductionBatchNumber"]}
    >>> extender.getOrder(order)["default"]
    ['Client', 'Contact', 'ProductionBatchNumber', 'Batch', 'Remarks']
