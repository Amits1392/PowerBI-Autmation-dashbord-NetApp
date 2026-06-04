import re


class CapacityCollector:

    def __init__(self, ssh_client):
        self.ssh = ssh_client

    # =====================================================
    # Convert MB/GB/TB/PB to TB
    # =====================================================

    def size_to_tb(self, value):

        value = value.strip()

        match = re.match(
            r"([\d\.]+)\s*(MB|GB|TB|PB)",
            value,
            re.IGNORECASE
        )

        if not match:
            return 0

        size = float(match.group(1))
        unit = match.group(2).upper()

        if unit == "MB":
            return size / 1024 / 1024

        if unit == "GB":
            return size / 1024

        if unit == "TB":
            return size

        if unit == "PB":
            return size * 1024

        return 0

    # =====================================================
    # Physical Capacity
    # disk show -fields physical-size
    # =====================================================

    def get_physical_capacity(self):

        output = self.ssh.run_command(
            "disk show -fields physical-size"
        )

        total_tb = 0

        for line in output.splitlines():

            match = re.search(
                r"([\d\.]+)\s*(GB|TB|PB)",
                line,
                re.IGNORECASE
            )

            if match:

                size = match.group(0)

                total_tb += self.size_to_tb(size)

        return round(total_tb, 3)

    # =====================================================
    # Aggregate Capacity
    # aggr show -root false
    # =====================================================

    def get_aggregate_capacity(self):

        output = self.ssh.run_command(
            "aggr show -root false -fields size,availsize,usedsize,volcount"
        )

        usable_tb = 0
        available_tb = 0
        used_tb = 0
        volume_count = 0

        for line in output.splitlines():

            if "aggregate" in line.lower():
                continue

            if "--------" in line:
                continue

            match = re.search(
                r"([\d\.]+[TGM]B)\s+([\d\.]+[TGM]B)\s+([\d\.]+[TGM]B)\s+(\d+)",
                line
            )

            if match:

                available_tb += self.size_to_tb(
                    match.group(1)
                )

                usable_tb += self.size_to_tb(
                    match.group(2)
                )

                used_tb += self.size_to_tb(
                    match.group(3)
                )

                volume_count += int(
                    match.group(4)
                )

        return {
            "usable_tb": round(usable_tb, 3),
            "available_tb": round(available_tb, 3),
            "used_tb": round(used_tb, 3),
            "volume_count": volume_count
        }

    # =====================================================
    # Object Store Capacity
    # aggr show-space
    # =====================================================

    def get_object_storage(self):

        output = self.ssh.run_command(
            "aggr show-space "
            "-fields object-store-logical-used "
            "-object-store-logical-used >0"
        )

        object_tb = 0

        for line in output.splitlines():

            match = re.search(
                r"([\d\.]+)(TB|GB|PB)",
                line
            )

            if match:

                object_tb += self.size_to_tb(
                    match.group(0)
                )

        return round(object_tb, 3)

    # =====================================================
    # CIFS Share Count
    # cifs share show
    # =====================================================

    def get_cifs_share_count(self):

        output = self.ssh.run_command(
            "cifs share show"
        )

        match = re.search(
            r"(\d+)\s+entries were displayed",
            output,
            re.IGNORECASE
        )

        if match:
            return int(match.group(1))

        return 0

    # =====================================================
    # Collect All
    # =====================================================

    def collect_cluster_data(
        self,
        cluster_name,
        cluster_ip,
        environment
    ):

        physical_tb = self.get_physical_capacity()

        aggr_data = self.get_aggregate_capacity()

        object_storage_tb = self.get_object_storage()

        total_used_tb = (
            aggr_data["used_tb"]
            + object_storage_tb
        )

        ru_count = (
            physical_tb
            + object_storage_tb
        )

        result = {

            "cluster_name": cluster_name,

            "cluster_ip": cluster_ip,

            "environment": environment,

            "physical_tb": round(
                physical_tb,
                3
            ),

            "usable_tb": round(
                aggr_data["usable_tb"],
                3
            ),

            "available_tb": round(
                aggr_data["available_tb"],
                3
            ),

            "used_tb": round(
                aggr_data["used_tb"],
                3
            ),

            "object_storage_tb": round(
                object_storage_tb,
                3
            ),

            "total_used_tb": round(
                total_used_tb,
                3
            ),

            "volume_count":
                aggr_data["volume_count"],

            "cifs_share_count":
                self.get_cifs_share_count(),

            "ru_count":
                round(
                    ru_count,
                    3
                )
        }

        return result