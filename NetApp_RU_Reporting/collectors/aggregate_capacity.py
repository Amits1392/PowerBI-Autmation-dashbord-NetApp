import re

from collectors.ssh_client import run_command


def convert_to_tb(value):

    value = value.strip()

    if value.endswith("TB"):
        return float(
            value.replace(
                "TB",
                ""
            )
        )

    if value.endswith("GB"):
        return float(
            value.replace(
                "GB",
                ""
            )
        ) / 1024

    if value.endswith("MB"):
        return float(
            value.replace(
                "MB",
                ""
            )
        ) / 1024 / 1024

    return 0


def get_aggregate_capacity(ip):

    output = run_command(
        ip,
        "aggr show"
    )

    usable_tb = 0
    available_tb = 0

    for line in output.splitlines():

        values = re.findall(
            r'[\d\.]+(?:TB|GB|MB)',
            line
        )

        if len(values) >= 2:

            usable_tb += convert_to_tb(
                values[0]
            )

            available_tb += convert_to_tb(
                values[1]
            )

    used_tb = usable_tb - available_tb

    return (

        round(
            usable_tb,
            3
        ),

        round(
            available_tb,
            3
        ),

        round(
            used_tb,
            3
        )

    )