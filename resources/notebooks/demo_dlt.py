# Databricks notebook source
# MAGIC %sql
# MAGIC CREATE OR REFRESH STREAMING TABLE st_orders
# MAGIC AS
# MAGIC select * from STREAM(`aws-dms`.bronze.dim_articles) 

# COMMAND ----------

# MAGIC %sql
# MAGIC CREATE OR REFRESH MATERIALIZED VIEW mv_orders
# MAGIC AS
# MAGIC select count(*) as count, article_id
# MAGIC from live.st_orders
# MAGIC GROUP BY article_id
# MAGIC
