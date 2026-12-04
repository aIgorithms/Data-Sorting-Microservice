from flask import Flask, request, jsonify
from datetime import date
import math

app = Flask(__name__)


def sort_data(data_list, sort_by, sort_order):
    if not isinstance(data_list, list):
        raise ValueError("Data must be a list.")

    if sort_order not in ("ascending", "descending"):
        raise ValueError("Order must be ascending or descending.")

    descending = sort_order == "descending"

    if sort_by == "number":
        for value in data_list:
            if type(value) not in (int, float):
                raise ValueError("All items must be numbers.")

            if isinstance(value, float) and not math.isfinite(value):
                raise ValueError("Numbers must be finite.")

        return sorted(data_list, reverse=descending)

    elif sort_by == "alphabetical":
        for value in data_list:
            if not isinstance(value, str):
                raise ValueError("All items must be text.")

        return sorted(data_list, key=str.lower, reverse=descending)

    elif sort_by == "date":
        for value in data_list:
            if not isinstance(value, str):
                raise ValueError("Dates must be in YYYY-MM-DD format.")

            date.fromisoformat(value)

        return sorted(data_list, key=date.fromisoformat, reverse=descending)

    else:
        raise ValueError("Sort type must be number, alphabetical, or date.")


@app.route("/sort", methods=["POST"])
def sort_request():
    request_data = request.get_json(silent=True)
    print("Request:", request_data, flush=True)

    try:
        if not isinstance(request_data, dict):
            raise ValueError("Request must be a JSON object.")

        sorted_list = sort_data(
            request_data.get("data"),
            request_data.get("sort_type", "number"),
            request_data.get("order", "ascending")
        )

        response_data = {
            "status": "success",
            "sorted_data": sorted_list
        }

        http_status = 200

    except ValueError as error:
        response_data = {
            "status": "error",
            "message": str(error)
        }

        http_status = 400

    print("Response:", response_data, flush=True)

    return jsonify(response_data), http_status


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5005)