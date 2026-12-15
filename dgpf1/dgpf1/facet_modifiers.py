import logging
from django.conf import settings
from provider.models import Provider

log = logging.getLogger(__name__)


def lookup_replace_provider_id(facets: dict) -> dict:
    """Replace all values within the Provider_ID with nice names from
    the lookup table above"""
    for facet in facets:
        if facet["field_name"] == "Provider_ID":
            for bucket in facet["buckets"]:
                try:
                    bucket["custom_display_value"] = Provider.objects.get(Provider_ID=bucket["value"]).Provider_Name
                except Provider.DoesNotExist:
                    log.warning(f"Provider {bucket['value']} is unknown and needs to be "
                                "added to the database!")
                    bucket["custom_display_value"] = "Other"
    return facets


def combine_info_group(facets: list) -> list:
    """Collapse Info_GroupID and Info_GroupName into a single 'Resource Group'
    facet that filters by name. Drops the raw ID facet from display."""
    combined = []
    for facet in facets:
        if facet["field_name"] == "Info_GroupID":
            continue
        if facet["field_name"] == "Info_GroupName":
            facet = dict(facet)
            facet["name"] = "Resource Group"
        combined.append(facet)
    return combined


SOFTWARE_V4_FACET_ORDER = [
    "Info_GroupName",
    "Info_ResourceName",
    "Organization_Name",
    "Keywords",
    "CreationTime",
]


def software_v4_facets(facets: list) -> list:
    """Tidy the access-software-v4 facets: drop junk buckets and order the
    facets from most to least useful for narrowing a search."""
    tidied = []
    for facet in facets:
        facet = dict(facet)
        if facet.get("buckets"):
            facet["buckets"] = [
                b for b in facet["buckets"]
                if str(b.get("value", "")).strip() not in ("", "undefined")
            ]
        tidied.append(facet)

    def sort_key(facet):
        name = facet["field_name"]
        if name in SOFTWARE_V4_FACET_ORDER:
            return SOFTWARE_V4_FACET_ORDER.index(name)
        return len(SOFTWARE_V4_FACET_ORDER)

    return sorted(tidied, key=sort_key)
