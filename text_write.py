import random
import statistics

file=open("data.txt","w")
for i in range(10):
    num1=random.randint(1,100)
    num2=random.randint(1,100)
    num3=random.randint(1,100)
    line=str(num1)+","+str(num2)+","+str(num3)+"\n"
    file.write(line)
file.close()

file=open("data.txt","r")
lines=file.readlines()
file.close()
second_column=[]
for line in lines:
    cleaned_line=line.strip()
    column=cleaned_line.split(",")
    second_column.append(float(column[1]))

max_num=max(second_column)
min_num=min(second_column)
avg_num=statistics.mean(second_column)
median_num=statistics.median(second_column)

print("最大值:",max_num)
print("最小值:",min_num)
print("平均值:",avg_num)
print("中位数:",median_num)