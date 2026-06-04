from collectors.ssh_client import run_command

def get_volume_count(ip):

    output = run_command(
        ip,
        "volume show"
    )

    return max(
        len(output.splitlines()) - 5,
        0
    )