CREATE TABLE IF NOT EXISTS cluster_capacity (

collection_date DATE NOT NULL,

collection_time TIMESTAMP NOT NULL,

cluster_name VARCHAR(100) NOT NULL,

cluster_ip VARCHAR(50),

environment VARCHAR(20),

disk_count BIGINT,

physical_tb NUMERIC(12,3),

usable_tb NUMERIC(12,3),

available_tb NUMERIC(12,3),

used_tb NUMERIC(12,3),

object_storage_tb NUMERIC(12,3),

volume_count BIGINT,

cifs_share_count BIGINT,

ru_count NUMERIC(12,3),

CONSTRAINT uq_cluster_day
UNIQUE (
    cluster_name,
    collection_date
)


);

CREATE TABLE IF NOT EXISTS monthly_ru_history (

month_date DATE NOT NULL,

environment VARCHAR(20) NOT NULL,

physical_tb NUMERIC(12,3),

object_storage_tb NUMERIC(12,3),

ru_count NUMERIC(12,3),

CONSTRAINT uq_month_env
UNIQUE (
    month_date,
    environment
)

);
