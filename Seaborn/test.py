import seaborn as sns
import matplotlib.pyplot as plt

# df = sb.load_dataset('tips')  # Built-in dataset
# print(df.head())  # First 5 rows
# sb.scatterplot(x='total_bill', y='tip', data=df)
# plt.title("Total Bill vs Tip")
# plt.show()
df=sns.load_dataset('tips')
print(df.head(15))
# sb.scatterplot(x='sex',y='smoker',data=df)
# plt.title('Sex Smoke Test')
# plt.show()
# sb.lineplot(x='size',y='tip',data=df)
# plt.title('Sex Smoke Test')
# plt.show()

# sb.boxplot(x='day', y='total_bill', data=df)
# plt.title("Boxplot: Bill by Day")
# plt.show()
# sns.violinplot(x='day', y='total_bill', data=df)
# plt.title("Violin Plot: Bill by Day")
# plt.show()
sns.countplot(x='day', data=df)
plt.title("Total Customers per Day")
plt.show()


