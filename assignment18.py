import pandas as pd

print("Creating a Pandas Series:")
data = [100, 200, 300, 400, 500]
series = pd.Series(data, index=['A', 'B', 'C', 'D', 'E'])
print(series)

print("Accessing Elements:")
print("Element at index B:", series['B'])
print("Element at index D:", series['D'])

print("Basic Operations on Series:")
print("Sum:", series.sum())
print("Average:", series.mean())
print("Maximum:", series.max())
print("Minimum:", series.min())

print("Performing Arithmetic Operations:")
print("Series + 10:", series + 10)
print("Series * 2:", series * 2)

print("Updating an Element:")
series['C'] = 350
print(series)

print("Checking Conditional Operation:")
print(series[series > 300])

