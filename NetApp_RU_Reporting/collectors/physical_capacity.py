import re

from collectors.ssh_client import run_command

def get_physical_capacity(ip):

    output = run_command(
        ip,
        "disk show -fields physical-size"
    )

    disk_count = 0

    physical_tb = 0

    for line in output.splitlines():

        matches = re.findall(
            r'([\d\.]+)(TB|GB)',
            line
        )

        if matches:

            size = float(matches[0][0])

            unit = matches[0][1]

            if unit == "GB":
                size = size / 1024

            disk_count += 1

            physical_tb += size

    return disk_count, round(
        physical_tb,
        3
    )