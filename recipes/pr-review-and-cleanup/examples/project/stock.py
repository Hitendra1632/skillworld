"""Low-stock alerts for a fictional shop. Rule from the ticket: alert when quantity is AT OR BELOW the threshold."""


def restock_alerts(items, threshold):
    low = (i["name"] for i in items if i["qty"] is not None and i["qty"] <= threshold)
    return list(dict.fromkeys(low))  # keeps first-seen order, drops duplicates
