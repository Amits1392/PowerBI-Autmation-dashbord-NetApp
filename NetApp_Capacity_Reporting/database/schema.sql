-- =====================================================
-- Database : netapp_reporting
-- Purpose  : NetApp Capacity & RU Reporting
-- =====================================================

-- =====================================================
-- Current Cluster Capacity
-- One row per cluster
-- Updated every run
-- =====================================================

CREATE TABLE IF NOT EXISTS current_cluster_capacity
(
    cluster_name        VARCHAR(100) PRIMARY KEY,
    cluster_ip          VARCHAR(50),
    environment         VARCHAR(20),

    collection_time     TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    physical_tb         NUMERIC(15,3),
    usable_tb           NUMERIC(15,3),
    available_tb        NUMERIC(15,3),
    used_tb             NUMERIC(15,3),

    object_storage_tb   NUMERIC(15,3),
    total_used_tb       NUMERIC(15,3),

    volume_count        BIGINT,
    cifs_share_count    BIGINT,

    ru_count            NUMERIC(15,3)
);



-- =====================================================
-- Daily Capacity History
-- One row per day
-- Keep only 15 days
-- Updated if script runs multiple times same day
-- =====================================================

CREATE TABLE IF NOT EXISTS daily_capacity_history
(
    collection_date     DATE PRIMARY KEY,

    collection_time     TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    physical_tb         NUMERIC(15,3),
    usable_tb           NUMERIC(15,3),
    available_tb        NUMERIC(15,3),
    used_tb             NUMERIC(15,3),

    object_storage_tb   NUMERIC(15,3),
    total_used_tb       NUMERIC(15,3),

    volume_count        BIGINT,
    cifs_share_count    BIGINT,

    ru_count            NUMERIC(15,3)
);



-- =====================================================
-- Monthly RU History
-- One row per month
-- Keep only 6 months
-- Updated if script runs multiple times in same month
-- =====================================================

CREATE TABLE IF NOT EXISTS monthly_ru_history
(
    month_date          DATE PRIMARY KEY,

    collection_time     TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    physical_tb         NUMERIC(15,3),
    usable_tb           NUMERIC(15,3),
    available_tb        NUMERIC(15,3),
    used_tb             NUMERIC(15,3),

    object_storage_tb   NUMERIC(15,3),
    total_used_tb       NUMERIC(15,3),

    volume_count        BIGINT,
    cifs_share_count    BIGINT,

    ru_count            NUMERIC(15,3)
);



-- =====================================================
-- Indexes
-- =====================================================

CREATE INDEX IF NOT EXISTS idx_current_cluster
ON current_cluster_capacity(cluster_name);

CREATE INDEX IF NOT EXISTS idx_daily_date
ON daily_capacity_history(collection_date);

CREATE INDEX IF NOT EXISTS idx_monthly_date
ON monthly_ru_history(month_date);