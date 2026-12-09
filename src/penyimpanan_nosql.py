import os
from dotenv import load_dotenv
from pymongo import MongoClient
from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from src.ingesti import buat_spark_session


def simpan_agregasi_ke_mongodb(
    spark: SparkSession,
    path_prediksi: str = "data/processed/prediksi_uji.parquet",
) -> None:
    load_dotenv()
    mongo_uri = os.getenv("MONGODB_URI")
    db_name = os.getenv("MONGODB_DB_NAME", "mahadata_tokopedia")

    if not mongo_uri:
        raise ValueError("Variabel lingkungan MONGODB_URI belum diatur pada berkas .env")

    df_pred = spark.read.parquet(path_prediksi)
    agregasi = (
        df_pred.groupBy("prediction")
        .agg(F.count("*").alias("jumlah_ulasan"))
        .toPandas()
        .to_dict(orient="records")
    )

    client = MongoClient(mongo_uri)
    db = client[db_name]
    koleksi = db["ringkasan_sentimen"]
    koleksi.delete_many({})
    if agregasi:
        koleksi.insert_many(agregasi)
    client.close()
    print(f"Berhasil menyimpan {len(agregasi)} dokumen agregasi ke MongoDB Atlas ({db_name}).")


if __name__ == "__main__":
    spark = buat_spark_session()
    simpan_agregasi_ke_mongodb(spark)
    spark.stop()