import pandas as pd
from datetime import datetime

from config.settings import (
    SSH_USERNAME,
    SSH_KEY_FILE
)

from database.db import Database

from collectors.ssh_client import SSHClient

from collectors.capacity_collector import (
    CapacityCollector
)


# =====================================================
# Load Inventory
# =====================================================

def load_inventory():

    df = pd.read_csv(
        "inventory/clusters.csv"
    )

    required_columns = [
        "cluster_name",
        "cluster_ip",
        "environment"
    ]

    for col in required_columns:

        if col not in df.columns:

            raise Exception(
                f"Missing column: {col}"
            )

    return df


# =====================================================
# Main
# =====================================================

def main():

    print(
        "\n========== NETAPP CAPACITY REPORTING ==========\n"
    )

    clusters = load_inventory()

    db = Database()

    # --------------------------------------------
    # Running Totals
    # --------------------------------------------

    total_physical_tb = 0

    total_usable_tb = 0

    total_available_tb = 0

    total_used_tb = 0

    total_object_tb = 0

    total_volume_count = 0

    total_cifs_count = 0

    total_ru_count = 0

    # --------------------------------------------
    # Cluster Collection
    # --------------------------------------------

    for _, row in clusters.iterrows():

        cluster_name = row["cluster_name"]

        cluster_ip = row["cluster_ip"]

        environment = row["environment"]

        print(
            f"\nCollecting : "
            f"{cluster_name} "
            f"({cluster_ip})"
        )

        try:

            ssh = SSHClient(
                hostname=cluster_ip,
                username=SSH_USERNAME,
                key_file=SSH_KEY_FILE
            )

            ssh.connect()

            collector = CapacityCollector(
                ssh
            )

            data = collector.collect_cluster_data(
                cluster_name=cluster_name,
                cluster_ip=cluster_ip,
                environment=environment
            )

            # --------------------------------
            # Update Current Table
            # --------------------------------

            db.upsert_current_cluster(
                data
            )

            # --------------------------------
            # Update Totals
            # --------------------------------

            total_physical_tb += \
                data["physical_tb"]

            total_usable_tb += \
                data["usable_tb"]

            total_available_tb += \
                data["available_tb"]

            total_used_tb += \
                data["used_tb"]

            total_object_tb += \
                data["object_storage_tb"]

            total_volume_count += \
                data["volume_count"]

            total_cifs_count += \
                data["cifs_share_count"]

            total_ru_count += \
                data["ru_count"]

            ssh.close()

            print(
                f"SUCCESS : "
                f"{cluster_name}"
            )

        except Exception as e:

            print(
                f"FAILED : "
                f"{cluster_name}"
            )

            print(str(e))

    # =================================================
    # Daily Summary
    # =================================================

    total_used_with_object = (
        total_used_tb
        + total_object_tb
    )

    db.upsert_daily_history(
        physical_tb=round(
            total_physical_tb,
            3
        ),

        usable_tb=round(
            total_usable_tb,
            3
        ),

        available_tb=round(
            total_available_tb,
            3
        ),

        used_tb=round(
            total_used_tb,
            3
        ),

        object_storage_tb=round(
            total_object_tb,
            3
        ),

        total_used_tb=round(
            total_used_with_object,
            3
        ),

        volume_count=
        total_volume_count,

        cifs_share_count=
        total_cifs_count,

        ru_count=round(
            total_ru_count,
            3
        )
    )

    # =================================================
    # Monthly Summary
    # =================================================

    db.upsert_monthly_history(

        physical_tb=round(
            total_physical_tb,
            3
        ),

        usable_tb=round(
            total_usable_tb,
            3
        ),

        available_tb=round(
            total_available_tb,
            3
        ),

        used_tb=round(
            total_used_tb,
            3
        ),

        object_storage_tb=round(
            total_object_tb,
            3
        ),

        total_used_tb=round(
            total_used_with_object,
            3
        ),

        volume_count=
        total_volume_count,

        cifs_share_count=
        total_cifs_count,

        ru_count=round(
            total_ru_count,
            3
        )
    )

    # =================================================
    # Cleanup
    # =================================================

    db.cleanup_daily_history()

    db.cleanup_monthly_history()

    db.close()

    print(
        "\n====================================="
    )

    print(
        "CAPACITY COLLECTION COMPLETED"
    )

    print(
        "=====================================\n"
    )


# =====================================================
# Entry Point
# =====================================================

if __name__ == "__main__":

    main()