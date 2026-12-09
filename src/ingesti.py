import os
from pyspark.sql import SparkSession


def buat_spark_session(app_name: str = "Mahadata-Tokopedia-Pipeline") -> SparkSession:
    return (
        SparkSession.builder
        .appName(app_name)
        .config("spark.sql.shuffle.partitions", "8")
        .getOrCreate()
    )


def muat_dan_simpan_parquet(
    spark: SparkSession,
    path_csv: str = "data/sample/tokopedia_sample.csv",
    path_parquet: str = "data/processed/tokopedia_raw.parquet",
) -> None:
    os.makedirs(os.path.dirname(path_parquet), exist_ok=True)
    df = spark.read.option("header", True).option("inferSchema", True).csv(path_csv)
    df.write.mode("overwrite").parquet(path_parquet)
    print(f"Ingesti selesai: {df.count()} baris tersimpan ke {path_parquet}")


if __name__ == "__main__":
    spark = buat_spark_session()
    muat_dan_simpan_parquet(spark)
    spark.stop()