import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pyspark.ml.evaluation import MulticlassClassificationEvaluator
from pyspark.sql import SparkSession
from sklearn.metrics import confusion_matrix
from src.ingesti import buat_spark_session


def evaluasi_model(
    spark: SparkSession,
    path_prediksi: str = "data/processed/prediksi_uji.parquet",
    folder_hasil: str = "results",
) -> None:
    os.makedirs(folder_hasil, exist_ok=True)
    df_pred = spark.read.parquet(path_prediksi)

    evaluator_f1 = MulticlassClassificationEvaluator(
        labelCol="label_sentimen", predictionCol="prediction", metricName="f1"
    )
    evaluator_acc = MulticlassClassificationEvaluator(
        labelCol="label_sentimen", predictionCol="prediction", metricName="accuracy"
    )

    macro_f1 = evaluator_f1.evaluate(df_pred)
    akurasi = evaluator_acc.evaluate(df_pred)

    df_metrik = pd.DataFrame(
        [{"Model": "LogisticRegression (Baseline)", "Macro_F1": round(macro_f1, 4), "Accuracy": round(akurasi, 4)}]
    )
    df_metrik.to_csv(os.path.join(folder_hasil, "metrik_evaluasi.csv"), index=False)

    pdf = df_pred.select("label_sentimen", "prediction").toPandas()
    cm = confusion_matrix(pdf["label_sentimen"], pdf["prediction"], labels=[0, 1, 2])

    plt.figure(figsize=(6, 5))
    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=["Negatif", "Netral", "Positif"],
        yticklabels=["Negatif", "Netral", "Positif"],
    )
    plt.xlabel("Prediksi Model")
    plt.ylabel("Label Aktual")
    plt.title("Confusion Matrix Klasifikasi Sentimen Tokopedia")
    plt.tight_layout()
    plt.savefig(os.path.join(folder_hasil, "confusion_matrix.png"), dpi=300)
    plt.close()
    print(f"Evaluasi selesai: Macro-F1 = {macro_f1:.4f}, Accuracy = {akurasi:.4f}")


if __name__ == "__main__":
    spark = buat_spark_session()
    evaluasi_model(spark)
    spark.stop()