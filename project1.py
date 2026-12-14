import pandas as pd
data=["it","ai","mis","db"]
df=pd.DataFrame(data)



data2=[["it",2],["ai",2],["mis",3],["db",4]]
df2=pd.DataFrame(data2,columns=("course","hours"))
print(df2)
print(df2["course"])
print(df2[["course"]])
print(df2.dtypes)





