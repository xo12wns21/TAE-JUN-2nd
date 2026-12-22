dupl_data3=df.duplicated(subset='name', keep='last')   # default : keep='first'
print(dupl_data3)