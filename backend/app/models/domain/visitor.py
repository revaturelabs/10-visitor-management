VISITOR_STATUSES = ["pre_registered", "checked_in", "checked_out", "cancelled"]
VISITOR_PURPOSES = ["meeting", "interview", "delivery", "maintenance", "other"]

VALID_STATUS_TRANSITIONS = {
    "pre_registered": ["checked_in", "cancelled"],
    "checked_in": ["checked_out"],
    "checked_out": [],
    "cancelled": [],
}
