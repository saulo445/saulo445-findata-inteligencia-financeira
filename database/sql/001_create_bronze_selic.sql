CREATE SCHEMA IF NOT EXISTS bronze;

CREATE TABLE IF NOT EXISTS bronze.bcb_meta_selic_daily (
    observation_date DATE NOT NULL,
    value NUMERIC(12, 6) NOT NULL,
    series_code INTEGER NOT NULL DEFAULT 432,
    source TEXT NOT NULL DEFAULT 'Banco Central do Brasil - SGS (Meta Selic)',
    collected_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT pk_bcb_meta_selic_daily PRIMARY KEY (observation_date, series_code),
    CONSTRAINT ck_bcb_meta_selic_daily_value_nonnegative CHECK (value >= 0)
);

COMMENT ON TABLE bronze.bcb_meta_selic_daily IS
    'Daily Copom Selic target observations from BCB SGS series 432, expressed in percent per year.';
