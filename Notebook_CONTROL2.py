# Databricks notebook source
data = [(1,"Ana"), (2,"Luis")]
df = spark.createDataFrame(data, ["id","nombre"])
df.show()