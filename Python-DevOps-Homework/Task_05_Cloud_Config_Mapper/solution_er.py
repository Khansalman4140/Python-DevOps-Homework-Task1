vm = {"id": 101, "ip": "192.168.1.10", "status": "running", "region": "us-east-1"}
vm["status"] = "stopped"
vm["region"] = "t3.large"
print(vm)