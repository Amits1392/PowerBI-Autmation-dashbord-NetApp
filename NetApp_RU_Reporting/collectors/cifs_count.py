from collectors.ssh_client import run_command

def get_cifs_count(ip):

    output = run_command(
        ip,
        "vserver cifs share show"
    )

    return max(
        len(output.splitlines()) - 5,
        0
    )