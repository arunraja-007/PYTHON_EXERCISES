from pyspark import SparkConf
from pyspark import SparkContext
from pyspark.sql import SparkSession
import sys
import os

python_path = sys.executable
os.environ['PYSPARK_PYTHON'] = python_path

print("zeyo")

conf = SparkConf().setAppName("pyspark").setMaster("local[*]").set("spark.driver.host","localhost")
sc = SparkContext(conf=conf)

spark = SparkSession.builder.getOrCreate()

data = sc.textFile("data/usdata.csv")

print()
print()




lendata = data.filter(lambda x : len(x)>200)

print()
print("===LENGTH GREATER THAN 200===")
print()

lendata.foreach(print)


print()
print("===flatdata===")
print()

flatdata = lendata.flatMap( lambda x : x.split(","))

flatdata.foreach(print)


print()
print("=============replacedata==================")
print()

repdata = flatdata.map(lambda x : x.replace("-",""))

repdata.foreach(print)




condata = repdata.map(lambda x : x + ",zeyo")


print()
print("=============condata==================")
print()

condata.foreach(print)