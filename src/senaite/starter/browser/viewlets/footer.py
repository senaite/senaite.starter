# -*- coding: utf-8 -*-

from bika.lims import api
from plone.app.layout.viewlets.common import FooterViewlet as Base
from Products.Five.browser.pagetemplatefile import ViewPageTemplateFile

LINKS = (
    {
        "title": "SENAITE LIMS",
        "url": "https://www.senaite.com",
        "icon": "fas fa-globe",
    },
    {
        "title": "Documentation",
        "url": "https://www.senaite.com/docs/installation",
        "icon": "fas fa-book",
    },
    {
        "title": "Source code on GitHub",
        "url": "https://github.com/senaite",
        "icon": "fa fa-code-branch",
    },
)


def get_laboratory():
    """Return the laboratory, which moved from bika_setup to setup in 2.7
    """
    for setup in (api.get_senaite_setup(), api.get_bika_setup()):
        laboratory = setup and setup.get("laboratory")
        if laboratory:
            return laboratory
    return None


def get_lab_name(laboratory):
    """Return the name of the laboratory or the site title
    """
    name = laboratory and laboratory.getName()
    if name:
        return api.safe_unicode(name)
    return api.safe_unicode(api.get_portal().Title())


def get_lab_url(laboratory):
    """Return the web address of the laboratory if it is a valid URL
    """
    url = laboratory and laboratory.getLabURL() or ""
    url = url.strip()
    if url.startswith(("http://", "https://")):
        return url
    return None


class FooterViewlet(Base):
    index = ViewPageTemplateFile("templates/footer.pt")

    def update(self):
        super(FooterViewlet, self).update()
        laboratory = get_laboratory()
        self.lab_name = get_lab_name(laboratory)
        self.lab_url = get_lab_url(laboratory)
        self.links = LINKS
