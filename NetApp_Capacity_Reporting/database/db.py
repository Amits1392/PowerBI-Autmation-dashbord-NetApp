import psycopg2
from psycopg2.extras import RealDictCursor

from config.settings import (
    DB_HOST,
    DB_PORT,
    DB_NAME,
    DB_USER,
    DB_PASSWORD
)


class Database:

    def __init__(self):

        self.conn = psycopg2.connect(
            host=DB_HOST,
            port=DB_PORT,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD
        )

        self.conn.autocommit = True

    # ==================================================
    # Current Cluster Capacity
    # ==================================================

    def upsert_current_cluster(self, data):

        query = """
        INSERT INTO current_cluster_capacity
        (
            cluster_name,
            cluster_ip,
            environment,
            collection_time,

            physical_tb,
            usable_tb,
            available_tb,
            used_tb,

            object_storage_tb,
            total_used_tb,

            volume_count,
            cifs_share_count,

            ru_count
        )
        VALUES
        (
            %(cluster_name)s,
            %(cluster_ip)s,
            %(environment)s,
            NOW(),

            %(physical_tb)s,
            %(usable_tb)s,
            %(available_tb)s,
            %(used_tb)s,

            %(object_storage_tb)s,
            %(total_used_tb)s,

            %(volume_count)s,
            %(cifs_share_count)s,

            %(ru_count)s
        )

        ON CONFLICT (cluster_name)
        DO UPDATE SET

            cluster_ip = EXCLUDED.cluster_ip,
            environment = EXCLUDED.environment,

            collection_time = NOW(),

            physical_tb = EXCLUDED.physical_tb,
            usable_tb = EXCLUDED.usable_tb,
            available_tb = EXCLUDED.available_tb,
            used_tb = EXCLUDED.used_tb,

            object_storage_tb = EXCLUDED.object_storage_tb,
            total_used_tb = EXCLUDED.total_used_tb,

            volume_count = EXCLUDED.volume_count,
            cifs_share_count = EXCLUDED.cifs_share_count,

            ru_count = EXCLUDED.ru_count;
        """

        cur = self.conn.cursor()
        cur.execute(query, data)
        cur.close()

    # ==================================================
    # Daily History
    # ==================================================

    def upsert_daily_history(
        self,
        physical_tb,
        usable_tb,
        available_tb,
        used_tb,
        object_storage_tb,
        total_used_tb,
        volume_count,
        cifs_share_count,
        ru_count
    ):

        query = """
        INSERT INTO daily_capacity_history
        (
            collection_date,
            collection_time,

            physical_tb,
            usable_tb,
            available_tb,
            used_tb,

            object_storage_tb,
            total_used_tb,

            volume_count,
            cifs_share_count,

            ru_count
        )
        VALUES
        (
            CURRENT_DATE,
            NOW(),

            %s,
            %s,
            %s,
            %s,

            %s,
            %s,

            %s,
            %s,

            %s
        )

        ON CONFLICT (collection_date)

        DO UPDATE SET

            collection_time = NOW(),

            physical_tb = EXCLUDED.physical_tb,
            usable_tb = EXCLUDED.usable_tb,
            available_tb = EXCLUDED.available_tb,
            used_tb = EXCLUDED.used_tb,

            object_storage_tb = EXCLUDED.object_storage_tb,
            total_used_tb = EXCLUDED.total_used_tb,

            volume_count = EXCLUDED.volume_count,
            cifs_share_count = EXCLUDED.cifs_share_count,

            ru_count = EXCLUDED.ru_count;
        """

        cur = self.conn.cursor()

        cur.execute(
            query,
            (
                physical_tb,
                usable_tb,
                available_tb,
                used_tb,
                object_storage_tb,
                total_used_tb,
                volume_count,
                cifs_share_count,
                ru_count
            )
        )

        cur.close()

    # ==================================================
    # Monthly History
    # ==================================================

    def upsert_monthly_history(
        self,
        physical_tb,
        usable_tb,
        available_tb,
        used_tb,
        object_storage_tb,
        total_used_tb,
        volume_count,
        cifs_share_count,
        ru_count
    ):

        query = """
        INSERT INTO monthly_ru_history
        (
            month_date,
            collection_time,

            physical_tb,
            usable_tb,
            available_tb,
            used_tb,

            object_storage_tb,
            total_used_tb,

            volume_count,
            cifs_share_count,

            ru_count
        )
        VALUES
        (
            date_trunc('month', CURRENT_DATE)::date,
            NOW(),

            %s,
            %s,
            %s,
            %s,

            %s,
            %s,

            %s,
            %s,

            %s
        )

        ON CONFLICT (month_date)

        DO UPDATE SET

            collection_time = NOW(),

            physical_tb = EXCLUDED.physical_tb,
            usable_tb = EXCLUDED.usable_tb,
            available_tb = EXCLUDED.available_tb,
            used_tb = EXCLUDED.used_tb,

            object_storage_tb = EXCLUDED.object_storage_tb,
            total_used_tb = EXCLUDED.total_used_tb,

            volume_count = EXCLUDED.volume_count,
            cifs_share_count = EXCLUDED.cifs_share_count,

            ru_count = EXCLUDED.ru_count;
        """

        cur = self.conn.cursor()

        cur.execute(
            query,
            (
                physical_tb,
                usable_tb,
                available_tb,
                used_tb,
                object_storage_tb,
                total_used_tb,
                volume_count,
                cifs_share_count,
                ru_count
            )
        )

        cur.close()

    # ==================================================
    # Cleanup
    # ==================================================

    def cleanup_daily_history(self):

        query = """
        DELETE
        FROM daily_capacity_history
        WHERE collection_date <
        CURRENT_DATE - INTERVAL '15 days';
        """

        cur = self.conn.cursor()
        cur.execute(query)
        cur.close()

    def cleanup_monthly_history(self):

        query = """
        DELETE
        FROM monthly_ru_history
        WHERE month_date <
        (
            date_trunc('month', CURRENT_DATE)
            - interval '6 months'
        );
        """

        cur = self.conn.cursor()
        cur.execute(query)
        cur.close()

    # ==================================================
    # Reporting Queries
    # ==================================================

    def get_current_capacity(self):

        cur = self.conn.cursor(
            cursor_factory=RealDictCursor
        )

        cur.execute(
            """
            SELECT *
            FROM current_cluster_capacity
            ORDER BY cluster_name
            """
        )

        rows = cur.fetchall()

        cur.close()

        return rows

    def get_daily_history(self):

        cur = self.conn.cursor(
            cursor_factory=RealDictCursor
        )

        cur.execute(
            """
            SELECT *
            FROM daily_capacity_history
            ORDER BY collection_date
            """
        )

        rows = cur.fetchall()

        cur.close()

        return rows

    def get_monthly_history(self):

        cur = self.conn.cursor(
            cursor_factory=RealDictCursor
        )

        cur.execute(
            """
            SELECT *
            FROM monthly_ru_history
            ORDER BY month_date
            """
        )

        rows = cur.fetchall()

        cur.close()

        return rows

    # ==================================================
    # Close
    # ==================================================

    def close(self):

        if self.conn:
            self.conn.close()