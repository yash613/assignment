# TEST 2: Ansible Automation

## Overview

This test uses Ansible to manage and monitor services across multiple hosts.

---

## Inventory

Defines:

* host1 → httpd
* host2 → rabbitmq
* host3 → postgresql

---

## Playbook

### Run Command

```bash
ansible-playbook test2playbook.yml -i inventory -e action=<action_name>
```

---

## Actions

### 1. verify_install

* Checks if service is installed
* Installs httpd as an example

---

### 2. check-disk

* Checks disk usage using `df`
* Alerts if usage > 80%
* Sends email notification

---

### 3. check-status

* Calls REST API from TEST 1
* Returns application status

---

## Requirements

* SSH access to all hosts
* Sudo privileges (`become: yes`)
* Python installed on target machines

---

## Notes

* Service names may vary by OS
* Email assumes local mail setup
