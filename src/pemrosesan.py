import os
from pyspark.sql import DataFrame, SparkSession
from pyspark.sql import functions as F
from src.ingesti import buat_spark_session


def bersihkan_teks_dan_label(df: DataFrame) -> DataFrame:
    df_bersih = df.dropna(subset=["content", "score"])
    df_bersih = df_bersih.withColumn(
        "content_clean",
        F.trim(F.regexp_replace(F.lower(F.col("content")), r"[^a-z0-9\s]", " ")),
    )
    df_bersih = df_bersih.withColumn(
        "content_clean",
        F.regexp_replace(F.col("content_clean"), r"\s+", " "),
    )
    df_bersih = df_bersih.filter(F.length(F.col("content_clean")) > 3)
    df_bersih = df_bersih.dropDuplicates(["content_clean", "at"])
    df_bersih = df_bersih.withColumn(
        "label_sentimen",
        F.when(F.col("score") <= 2, 0)
        .when(F.col("score") == 3, 1)
        .otherwise(2),
    )
    return df_bersih.select("score", "at", "content_clean", "thumbsUpCount", "label_sentimen")


def jalankan_pemrosesan(
    spark: SparkSession,
    path_input: str = "data/processed/tokopedia_raw.parquet",
    path_output: str = "data/processed/tokopedia_clean.parquet",
) -> None:
    os.makedirs(os.path.dirname(path_output), exist_ok=True)
    df = spark.read.parquet(path_input)
    df_hasil = bersihkan_teks_dan_label(df)
    df_hasil.write.mode("overwrite").parquet(path_output)
    print(f"Pemrosesan selesai: {df_hasil.count()} baris bersih tersimpan ke {path_output}")


if __name__ == "__main__":
    spark = buat_spark_session()
    jalankan_pemrosesan(spark)
    spark.stop()