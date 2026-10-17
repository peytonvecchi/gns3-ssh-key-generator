#!/usr/bin/env python3

import netmiko
import requests
from variables import password, base_url, project_id

def main():

    url = f"{base_url}/v2/projects/{project_id}/nodes"

    response = requests.get(url, auth=("admin", password))

    response.raise_for_status()

    nodes = response.json()

    for node in nodes:
        if node["node_type"] == "iou":
            print(node["name"])
            node_host = node["console_host"]
            node_port = node["console"]
            break

    router = {
        "device_type":"cisco_ios_telnet",
        "host":node_host,
        "port":node_port,
        "username":"admin",
        "password":"cisco1"
        }

    connection = netmiko.ConnectHandler(**router)

    print("Connected to R1!")

    output = connection.send_command("show version")
    print(output)

    connection.disconnect()



if __name__ == "__main__":
    main()