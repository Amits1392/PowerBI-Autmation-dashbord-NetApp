def calculate_summary(df):

    summary = {

        "physical_tb":
            round(
                df["physical_tb"].sum(),
                3
            ),

        "object_tb":
            round(
                df["object_storage_tb"].sum(),
                3
            ),

        "ru_count":
            round(
                df["ru_count"].sum(),
                3
            ),

        "disk_count":
            int(
                df["disk_count"].sum()
            ),

        "volume_count":
            int(
                df["volume_count"].sum()
            ),

        "cifs_count":
            int(
                df["cifs_share_count"].sum()
            )

    }

    return summary