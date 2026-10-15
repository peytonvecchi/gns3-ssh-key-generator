#!/bin/python3

import requests
from variables import password, base_url, project_id

def main():

    url = f"{base_url}/v2/projects/{project_id}/nodes"

    print(url)

    response = requests.get(url, auth=("admin", password))

    print(response)
    print(response.json())


if __name__ == "__main__":
    main()