import os
from pyspark.ml import Pipeline
from pyspark.ml.classification import LogisticRegression
from pyspark.ml.feature import HashingTF, IDF, StopWordsRemover, Tokenizer
from pyspark.sql import SparkSession
from src.ingesti import buat_spark_session


def latih_model_sentimen(
    spark: SparkSession,
    path_data: str = "data/processed/tokopedia_clean.parquet",
    path_model: str = "models/logreg_sentimen",
    path_prediksi: str = "data/processed/prediksi_uji.parquet",
    seed: int = 42,
) -> None:
    os.makedirs(os.path.dirname(path_model), exist_ok=True)
    os.makedirs(os.path.dirname(path_prediksi), exist_ok=True)

    df = spark.read.parquet(path_data)
    train_df, test_df = df.randomSplit([0.8, 0.2], seed=seed)

    tokenizer = Tokenizer(inputCol="content_clean", outputCol="words")
    remover = StopWordsRemover(inputCol="words", outputCol="filtered_words")
    hashing_tf = HashingTF(inputCol="filtered_words", outputCol="raw_features", numFeatures=10000)
    idf = IDF(inputCol="raw_features", outputCol="features")
    lr = LogisticRegression(
        featuresCol="features",
        labelCol="label_sentimen",
        maxIter=20,
        regParam=0.01,
    )

    pipeline = Pipeline(stages=[tokenizer, remover, hashing_tf, idf, lr])
    model = pipeline.fit(train_df)
    model.write().overwrite().save(path_model)

    prediksi = model.transform(test_df)
    prediksi.select("content_clean", "label_sentimen", "prediction").write.mode("overwrite").parquet(path_prediksi)
    print(f"Pelatihan model selesai. Model disimpan di {path_model}")


if __name__ == "__main__":
    spark = buat_spark_session()
    latih_model_sentimen(spark)
    spark.stop()