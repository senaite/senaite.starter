# -*- coding: utf-8 -*-

from bika.lims import api
from bika.lims.utils import get_link
from senaite.app.listing.interfaces import IListingView
from senaite.app.listing.interfaces import IListingViewAdapter
from senaite.app.listing.utils import add_column
from zope.component import adapter
from zope.interface import implementer


@implementer(IListingViewAdapter)
@adapter(IListingView)
class SampleListingViewAdapter(object):

    def __init__(self, listing, context):
        self.listing = listing
        self.context = context
        self.api_url = None

    def before_render(self):
        portal_url = api.get_url(api.get_portal())
        self.api_url = "{}/@@API/senaite/v1".format(portal_url)
        # Add new column for all available states
        states = [state["id"] for state in self.listing.review_states]
        add_column(
            listing=self.listing,
            column_id="APIURL",
            column_values={
                "title": "API URL",
                "sortable": False,
            },
            review_states=states)

    def folder_item(self, obj, item, index):
        # obj is a catalog brain: UID and id are in its metadata, so the
        # object is not woken up for every row
        url = "{}/{}".format(self.api_url, api.get_uid(obj))
        item["APIURL"] = get_link(url, value=api.get_id(obj))
        return item
