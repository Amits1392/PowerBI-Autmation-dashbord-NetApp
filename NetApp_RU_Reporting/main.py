import pandas as pd

from datetime import datetime

from sqlalchemy import text

from database.db import engine

from collectors.physical_capacity import (
    get_physical_capacity
)

from collectors.aggregate_capacity import (
    get_aggregate_capacity
)

from collectors.object_storage import (
    get_object_storage
)

from collectors.volume_count import (
    get_volume_count
)

from collectors.cifs_count import (
    get_cifs_count
)

clusters = pd.read_csv(
    "inventory/clusters.csv"
)

rows = []

collection_time = datetime.now()

today = collection_time.date()

for _, row in clusters.iterrows():

    cluster_name = row["cluster"]

    cluster_ip = row["ip"]

    environment = row["type"].upper()

    print(
        f"\nCollecting data from {cluster_name}"
    )

    try:

        disk_count, physical_tb = \
            get_physical_capacity(
                cluster_ip
            )

        usable_tb, available_tb, used_tb = \
            get_aggregate_capacity(
                cluster_ip
            )

        volume_count = \
            get_volume_count(
                cluster_ip
            )

        cifs_count = \
            get_cifs_count(
                cluster_ip
            )

        object_storage_tb = 0

        if environment == "CVO":

            try:

                object_storage_tb = \
                    get_object_storage(
                        cluster_ip
                    )

            except Exception:

                object_storage_tb = 0

        ru_count = round(
            physical_tb +
            object_storage_tb,
            3
        )

        rows.append({

            "collection_date":
                today,

            "collection_time":
                collection_time,

            "cluster_name":
                cluster_name,

            "cluster_ip":
                cluster_ip,

            "environment":
                environment,

            "disk_count":
                disk_count,

            "physical_tb":
                physical_tb,

            "usable_tb":
                usable_tb,

            "available_tb":
                available_tb,

            "used_tb":
                used_tb,

            "object_storage_tb":
                object_storage_tb,

            "volume_count":
                volume_count,

            "cifs_share_count":
                cifs_count,

            "ru_count":
                ru_count

        })

        print(
            f"SUCCESS : {cluster_name}"
        )

        print(
            f"Physical={physical_tb} TB | "
            f"Usable={usable_tb} TB | "
            f"Available={available_tb} TB | "
            f"Used={used_tb} TB | "
            f"Object={object_storage_tb} TB | "
            f"RU={ru_count}"
        )

    except Exception as e:

        print(
            f"FAILED : {cluster_name}"
        )

        print(e)

df = pd.DataFrame(rows)

if not df.empty:

    #
    # DAILY TABLE
    #

    with engine.begin() as conn:

        for _, row in df.iterrows():

            conn.execute(

                text(
                    """
                    DELETE FROM cluster_capacity
                    WHERE cluster_name=:cluster_name
                    AND collection_date=:collection_date
                    """
                ),

                {
                    "cluster_name":
                        row["cluster_name"],

                    "collection_date":
                        row["collection_date"]
                }

            )

    df.to_sql(

        "cluster_capacity",

        engine,

        if_exists="append",

        index=False

    )

    #
    # MONTHLY TABLE
    #

    month_date = collection_time.replace(
        day=1
    ).date()

    monthly_df = (

        df.groupby(
            "environment"
        )

        .agg({

            "physical_tb":
                "sum",

            "object_storage_tb":
                "sum",

            "ru_count":
                "sum"

        })

        .reset_index()

    )

    monthly_df["month_date"] = month_date

    with engine.begin() as conn:

        for _, row in monthly_df.iterrows():

            conn.execute(

                text(
                    """
                    DELETE FROM monthly_ru_history
                    WHERE month_date=:month_date
                    AND environment=:environment
                    """
                ),

                {
                    "month_date":
                        row["month_date"],

                    "environment":
                        row["environment"]
                }

            )

    monthly_df.to_sql(

        "monthly_ru_history",

        engine,

        if_exists="append",

        index=False

    )

    print(
        "\n==================================="
    )

    print(
        "DAILY TABLE UPDATED"
    )

    print(
        "MONTHLY TABLE UPDATED"
    )

    print(
        "===================================\n"
    )

else:

    print(
        "\nNo records collected"
    )