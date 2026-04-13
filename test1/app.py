from flask import Flask, request, jsonify
from elasticsearch import Elasticsearch
from datetime import datetime

app = Flask(__name__)

# connect to Elasticsearch
# using basic auth and it's open for simplicity
# use env vars in real world
es = Elasticsearch(
    "https://aghent-builder-f18136.es.us-east-2.aws.elastic-cloud.com/",
    basic_auth=("yash", "test@123")
)

if not es.ping():
    print("Elasticsearch not reachable")

INDEX = "service-status"


@app.route("/add", methods=["POST"])
def add_data():
    data = request.get_json()

    if not data:
        return jsonify({"error": "No JSON payload provided"}), 400

    data["@timestamp"] = datetime.utcnow().isoformat()
    
    try:
        es.index(index=INDEX, document=data)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


    return jsonify({"message": "Data inserted successfully"}), 200


@app.route("/healthcheck", methods=["GET"])
def healthcheck_all():
    res = es.search(
        index=INDEX,
        size=100,
        sort=[{"@timestamp": "desc"}]
    )

    services = {}
    for hit in res["hits"]["hits"]:
        src = hit["_source"]
        service = src["service_name"]
        status = src["service_status"]

        # keep latest status only
        if service not in services:
            services[service] = status

    overall_status = "UP" if all(s == "UP" for s in services.values()) else "DOWN"

    return jsonify({
        "application": "rbcapp1",
        "status": overall_status,
        "services": services
    })


@app.route("/healthcheck/<service_name>", methods=["GET"])
def healthcheck_service(service_name):
    res = es.search(
        index=INDEX,
        size=1,
        query={
            "term": {
                "service_name.keyword": service_name
            }
        },
        sort=[{"@timestamp": "desc"}]
    )

    hits = res["hits"]["hits"]

    if not hits:
        return jsonify({"error": "Service not found"}), 404

    ##status = hits[0]["_source"]["service_status"]
    src = hits[0]["_source"]

    return jsonify({
        "service_name": service_name,
        "status": src["service_status"],
        "host_name": src["host_name"]
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)