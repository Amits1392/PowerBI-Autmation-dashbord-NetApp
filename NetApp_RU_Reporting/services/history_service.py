from sqlalchemy import text

from database.db import engine

from datetime import datetime

def update_history(df):

```
month_date = datetime.today().replace(
    day=1
).date()

grouped = (

    df.groupby(
        "environment"
    )

    .agg({

        "physical_tb":"sum",

        "object_storage_tb":"sum",

        "ru_count":"sum"

    })

    .reset_index()

)

with engine.begin() as conn:

    for _, row in grouped.iterrows():

        conn.execute(

            text("""

            DELETE FROM monthly_ru_history

            WHERE month_date=:month_date

            AND environment=:environment

            """),

            {

                "month_date":
                    month_date,

                "environment":
                    row["environment"]

            }

        )

    grouped["month_date"] = month_date

    grouped.to_sql(

        "monthly_ru_history",

        engine,

        if_exists="append",

        index=False

    )
```
