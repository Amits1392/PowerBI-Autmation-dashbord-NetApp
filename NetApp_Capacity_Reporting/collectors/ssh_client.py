import paramiko


class SSHClient:

    def __init__(
        self,
        hostname,
        username,
        key_file="/root/.ssh/id_rsa",
        port=22,
        timeout=30
    ):

        self.hostname = hostname
        self.username = username
        self.key_file = key_file
        self.port = port
        self.timeout = timeout

        self.client = None

    # ==========================================
    # Connect using SSH Key
    # ==========================================

    def connect(self):

        try:

            self.client = paramiko.SSHClient()

            self.client.set_missing_host_key_policy(
                paramiko.AutoAddPolicy()
            )

            self.client.connect(
                hostname=self.hostname,
                username=self.username,
                key_filename=self.key_file,
                port=self.port,
                timeout=self.timeout,
                look_for_keys=False,
                allow_agent=False
            )

            return True

        except Exception as e:

            raise Exception(
                f"SSH Connection Failed "
                f"({self.hostname}) : {str(e)}"
            )

    # ==========================================
    # Run Command
    # ==========================================

    def run_command(self, command):

        try:

            stdin, stdout, stderr = \
                self.client.exec_command(command)

            output = stdout.read().decode(
                "utf-8",
                errors="ignore"
            )

            error = stderr.read().decode(
                "utf-8",
                errors="ignore"
            )

            if error.strip():

                print(
                    f"[WARNING] {command}: "
                    f"{error.strip()}"
                )

            return output

        except Exception as e:

            raise Exception(
                f"Command Failed "
                f"({command}) : {str(e)}"
            )

    # ==========================================
    # Validate Login
    # ==========================================

    def validate_connection(self):

        try:

            output = self.run_command(
                "cluster identity show"
            )

            return bool(output)

        except Exception:

            return False

    # ==========================================
    # Get Cluster Name
    # ==========================================

    def get_cluster_name(self):

        try:

            output = self.run_command(
                "cluster identity show"
            )

            for line in output.splitlines():

                if "Cluster Name:" in line:

                    return (
                        line.split(":")[1]
                        .strip()
                    )

            return "UNKNOWN"

        except Exception:

            return "UNKNOWN"

    # ==========================================
    # Run Multiple Commands
    # ==========================================

    def run_commands(self, commands):

        results = {}

        for cmd in commands:

            try:

                results[cmd] = self.run_command(
                    cmd
                )

            except Exception as e:

                results[cmd] = str(e)

        return results

    # ==========================================
    # Close Connection
    # ==========================================

    def close(self):

        if self.client:

            self.client.close()

    # ==========================================
    # Context Manager
    # ==========================================

    def __enter__(self):

        self.connect()

        return self

    def __exit__(
        self,
        exc_type,
        exc_val,
        exc_tb
    ):

        self.close()