#!/usr/bin/env python3

from concurrent.futures import ThreadPoolExecutor
from netmiko import ConnectHandler
import requests
import time
from variables import port, username, password, cisco_username, cisco_password, project_id

def main():
    url = f"http://localhost:{port}/v2/projects/{project_id}/nodes"
    credentials = (username, password)

    response = requests.get(url=url, auth=credentials)
    response.raise_for_status()
    nodes = response.json()

    with ThreadPoolExecutor(max_workers=5) as executor:
        list(executor.map(set_ssh_keys, nodes))

def set_ssh_keys(node):
    print(f"Creating SSH key for {node["name"]}...")
    device = {
        "device_type": "cisco_ios_telnet",
        "host": "127.0.0.1",
        "username": cisco_username,
        "password": cisco_password,
        "port": int(node["console"])
    }
    with ConnectHandler(**device) as conn:
        conn.enable()
        conn.send_command("crypto key generate rsa")
        time.sleep(1)
        conn.send_command("4096")
    print(f"SSH key created for {node["name"]}")

if __name__ == "__main__":
    main()
