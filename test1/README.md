# TEST 1: Service Monitoring and REST API

## Overview

This test monitors Linux services (httpd, rabbitmq, postgresql) and exposes their status via a REST API using Elasticsearch.

---

## Part A: Monitoring Script

### Description

* Checks service status using `systemctl`

* Generates JSON files with:

  * service_name
  * service_status
  * host_name

* Running the script will generate one JSON file per service (total 3 files)

### Run

```bash
python3 monitor_services.py
```

---

## Part B: REST API

### Description

* Accepts JSON data and stores it in Elasticsearch
* Provides endpoints to fetch service and application status

### Setup

```bash
pip install flask elasticsearch
```

### Run

```bash
python3 app.py
```

---

## Endpoints

### POST /add

* Inserts service data into Elasticsearch
* Accepts JSON payload (generated from monitoring script)

Example:

```json
{
  "service_name": "httpd",
  "service_status": "UP",
  "host_name": "host1"
}
```

---

### GET /healthcheck

* Returns overall application status

---

### GET /healthcheck/{service}

* Returns status of a specific service

---

## NOTES

* Elasticsearch is hosted on a cloud cluster
* The application connects to the cluster using basic authentication
* Connection details (URL, username, password) are configured in the script
