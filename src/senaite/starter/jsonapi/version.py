# -*- coding: utf-8 -*-

import pkg_resources
from senaite.jsonapi import url_for
from senaite.jsonapi.v1 import add_route

from senaite.starter import PRODUCT_NAME

URL_KEY = "senaite.starter.jsonapi.version"


def get_version():
    """Return the version of the installed package
    """
    return pkg_resources.get_distribution(PRODUCT_NAME).version


@add_route("/senaite.starter/version", URL_KEY, methods=["GET"])
def version(context, request):
    """Version endpoint at @@API/senaite/v1/senaite.starter/version
    """
    return {
        "url": url_for(URL_KEY),
        "version": get_version(),
        "license": "GPLv2",
        "copyright": "2024, RIDING BYTES GmbH",
    }
