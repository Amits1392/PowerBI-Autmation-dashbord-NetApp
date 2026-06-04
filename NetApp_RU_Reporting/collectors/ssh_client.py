import paramiko

from config.settings import *

def run_command(ip, command):

    ssh = paramiko.SSHClient()

    ssh.set_missing_host_key_policy(
        paramiko.AutoAddPolicy()
    )

    ssh.connect(
        hostname=ip,
        username=SSH_USER,
        key_filename=SSH_KEY
    )

    stdin, stdout, stderr = ssh.exec_command(
        command
    )

    output = stdout.read().decode()

    ssh.close()

    return output