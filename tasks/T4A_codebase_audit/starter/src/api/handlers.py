"""API request handlers."""


def get_user(user_id):
    # TODO: add caching for frequently-accessed users
    return {"id": user_id, "name": "placeholder"}


def update_user(user_id, data):
    # FIXME: race condition between read and write
    user = get_user(user_id)
    user.update(data)
    return user


def list_users(limit=10, offset=0):
    """List users with pagination."""
    users = []
    for i in range(offset, offset + limit):
        users.append({"id": i, "name": f"user-{i}"})
    return users


def handle_complex_request(request):
    """A deliberately long function that exceeds 50 body lines."""
    result = {}
    if request.get("type") == "user":
        result["category"] = "user"
        user_id = request.get("id")
        if user_id:
            result["user_id"] = user_id
            user = get_user(user_id)
            if user:
                result["user_data"] = user
                for key in ["name", "email", "age"]:
                    if key in user:
                        result[f"user_{key}"] = user[key]
                if request.get("include_history"):
                    result["history"] = []
                    for i in range(10):
                        result["history"].append({"event": f"event-{i}", "ts": i})
                if request.get("include_permissions"):
                    result["permissions"] = ["read", "write"]
                    if request.get("admin"):
                        result["permissions"].append("admin")
                if request.get("include_metadata"):
                    result["metadata"] = {
                        "source": "api",
                        "version": 1,
                        "tags": [],
                    }
                    for tag in request.get("tags", []):
                        result["metadata"]["tags"].append(tag)
            else:
                result["error"] = "user_not_found"
        else:
            result["error"] = "missing_id"
    elif request.get("type") == "post":
        result["category"] = "post"
        post_id = request.get("id")
        if post_id:
            result["post_id"] = post_id
            result["post_data"] = {"id": post_id, "content": "placeholder"}
            if request.get("include_comments"):
                result["comments"] = []
                for i in range(5):
                    result["comments"].append({"id": i, "text": f"comment-{i}"})
        else:
            result["error"] = "missing_id"
    else:
        result["error"] = "unknown_type"
    result["status"] = "complete"
    return result
