# =====================================================
# PostgreSQL Configuration
# =====================================================

DB_HOST = "localhost"

DB_PORT = 5432

DB_NAME = "netapp_reporting"

DB_USER = "netappadmin"

DB_PASSWORD = "Netapp1!"


# =====================================================
# SSH Configuration
# =====================================================

SSH_USERNAME = "ansible"

SSH_KEY_FILE = "/home/ansible/.ssh/id_rsa"

SSH_PORT = 22

SSH_TIMEOUT = 30


# =====================================================
# Retention Policy
# =====================================================

DAILY_RETENTION_DAYS = 15

MONTHLY_RETENTION_MONTHS = 6


# =====================================================
# Report Configuration
# =====================================================

REPORT_DIRECTORY = "reports"

EXCEL_REPORT_NAME = "netapp_capacity_report.xlsx"


# =====================================================
# NetApp Commands
# =====================================================

PHYSICAL_CAPACITY_CMD = (
    "disk show -fields physical-size"
)

AGGREGATE_CAPACITY_CMD = (
    "aggr show -root false "
    "-fields size,availsize,usedsize,volcount"
)

OBJECT_STORAGE_CMD = (
    "aggr show-space "
    "-fields object-store-logical-used "
    "-object-store-logical-used >0"
)

CIFS_SHARE_CMD = (
    "cifs share show"
)

CLUSTER_IDENTITY_CMD = (
    "cluster identity show"
)


# =====================================================
# Environment Types
# =====================================================

ENV_ONPREM = "ONPREM"

ENV_CVO = "CVO"


# =====================================================
# Capacity Formulas
# =====================================================

"""
physical_tb

=
Sum of all disk physical-size
"""

"""
usable_tb

=
Sum of aggregate size
"""

"""
available_tb

=
Sum of aggregate availsize
"""

"""
used_tb

=
Sum of aggregate usedsize
"""

"""
object_storage_tb

=
Sum of object-store-logical-used
"""

"""
total_used_tb

=
used_tb
+
object_storage_tb
"""

"""
ru_count

=
physical_tb
+
object_storage_tb
"""


# =====================================================
# Excel Sheets
# =====================================================

CURRENT_CAPACITY_SHEET = (
    "Current Capacity"
)

DAILY_HISTORY_SHEET = (
    "Daily History"
)

MONTHLY_HISTORY_SHEET = (
    "Monthly History"
)


# =====================================================
# Logging
# =====================================================

LOG_LEVEL = "INFO"

LOG_FILE = "netapp_reporting.log"