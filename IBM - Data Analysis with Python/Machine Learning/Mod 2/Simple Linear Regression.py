import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
#matplotlib inline
url= "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-ML0101EN-SkillsNetwork/labs/Module%202/data/FuelConsumptionCo2.csv"
df=pd.read_csv(url) #reads the csv URL file
# verify successful load with some randomly selected records
print(df.sample(5))
#MODEL YEAR e.g. 2014
#MAKE e.g. VOLVO
#MODEL e.g. S60 AWD
#VEHICLE CLASS e.g. COMPACT
#ENGINE SIZE e.g. 3.0
#CYLINDERS e.g 6
#TRANSMISSION e.g. AS6
#FUEL TYPE e.g. Z
#FUEL CONSUMPTION in CITY(L/100 km) e.g. 13.2
#FUEL CONSUMPTION in HWY (L/100 km) e.g. 9.5
#FUEL CONSUMPTION COMBINED (L/100 km) e.g. 11.5
#FUEL CONSUMPTION COMBINED MPG (MPG) e.g. 25
#CO2 EMISSIONS (g/km) e.g. 182
print(df.describe()) #You can see from the statistics here that 75% of the cars have a combined fuel consumption falling within a range of up to almost three times that of the most efficient car, with respective values of 31 MPG and 11 MPG.
#The highest fuel consumer at 60 MPG is suspiciously high but could be legitimate.
#MODELYEAR has 0 standard deviation, and thus has no interesting information content.
cdf = df[['ENGINESIZE','CYLINDERS','FUELCONSUMPTION_COMB','CO2EMISSIONS']]
print(cdf.sample(9)) #selects a sample of 9 from the file

#Create a Histogram
viz = cdf[['CYLINDERS','ENGINESIZE','FUELCONSUMPTION_COMB','CO2EMISSIONS']] #selects the x and y values
viz.hist() #creates a histogram
plt.show() #shows the histogram

#create a Scatter plot
plt.scatter (cdf.FUELCONSUMPTION_COMB, cdf.CO2EMISSIONS, color='blue')
#above creates a scatter plot with the cdf dataframe using these 2 variables
plt.xlabel('FUELCONSUMPTION_COMB') #labels the x axis
plt.ylabel('Emission') #labels the y axis
plt.show() #shows the graph

#lets so another:
plt.scatter(cdf.ENGINESIZE, cdf.CO2EMISSIONS, color='blue') #first variable x, thne y, color blue
plt.xlabel('Engine size')
plt.ylabel('Emissions')
plt.xlim(0,27) #changes the x axis to 0 to 27
plt.show()



#Although perhaps not necessarily the ideal choice of input feature,
# for illustration purposes, you will use engine size to predict CO2
# emission with a linear regression model.
#You can begin the process by extracting the input feature and target
# output variables, X and y, from the dataset.
X = cdf.ENGINESIZE.to_numpy()
y = cdf.CO2EMISSIONS.to_numpy()
#split the dataset into mutually exclusive training and testing sets.
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X,y,test_size=0.2,random_state=42)

#the outputs are one demensional numpy arrays or vectors:
type(X_train), np.shape(X_train), np.shape(X_train)
# (numpy.ndarray, (853,), (853,))

#use scikit learn to build a model
from sklearn import linear_model

# create a model object
regressor = linear_model.LinearRegression()

# train the model on the training data
# X_train is a 1-D array but sklearn models expect a 2D array as input for the training data, with shape (n_observations, n_features).
# So we need to reshape it. We can let it infer the number of observations using '-1'.
regressor.fit(X_train.reshape(-1, 1), y_train)

# Print the coefficients
print ('Coefficients: ', regressor.coef_[0]) # with simple linear regression there is only one coefficient, here we extract it from the 1 by 1 array.
print ('Intercept: ',regressor.intercept_)

#You can visualize the goodness-of-fit of the model to the training
# data by plotting the fitted line over the data
#The regression model is the line given by y = intercept + coefficient * x
plt.scatter(X_train,y_train, color='blue')
plt.plot(X_train, regressor.coef_ * X_train + regressor.intercept_, '-r')
plt.xlabel('Engine size')
plt.ylabel('Emission')
plt.show()
'''You can compare the actual values and predicted values to calculate the
 accuracy of a regression model. Evaluation metrics play a key role in 
 the development of a model, as they provide insight into areas that 
 require improvement.

There are different model evaluation metrics, let's use MSE here to 
calculate the accuracy of our model based on the test set:

Mean Absolute Error: It is the mean of the absolute value of the 
errors. This is the easiest of the metrics to understand since it’s
 just an average error.

Mean Squared Error (MSE): MSE is the mean of the squared error. 
In fact, it's the metric used by the model to find the best fit 
line, and for that reason, it is also called the residual sum of squares.

Root Mean Squared Error (RMSE). RMSE simply transforms the MSE 
into the same units as the variables being compared, which can make 
it easier to interpret.

R-squared is not an error but rather a popular metric used to estimate
 the performance of your regression model. It represents how close the
  data points are to the fitted regression line. The higher the R-squared 
  value, the better the model fits your data. The best possible score is
  1.0 and it can be negative (because the model can be arbitrarily worse).'''
from sklearn.metrics import mean_absolute_error, mean_squared_error, root_mean_squared_error, r2_score
#use the predict method to make test predictions
y_test_ = regressor.predict(X_test.reshape(-1,1))

print('Mean absolute error: %.2f' % mean_absolute_error(y_test_, y_test))
print('Mean squared error %.2f' % mean_squared_error(y_test_, y_test))
print('Root mean squared error %.2f' % root_mean_squared_error(y_test_, y_test))
print('R2-score: %.2f' % r2_score(y_test_, y_test))

