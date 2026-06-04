import re

from collectors.ssh_client import run_command

def get_object_storage(ip):

    output = run_command(
        ip,
        "storage aggregate object-store show"
    )

    total = 0

    for line in output.splitlines():

        matches = re.findall(
            r'([\d\.]+)(TB|GB)',
            line
        )

        for val, unit in matches:

            size = float(val)

            if unit == "GB":
                size /= 1024

            total += size

    return round(total,3)