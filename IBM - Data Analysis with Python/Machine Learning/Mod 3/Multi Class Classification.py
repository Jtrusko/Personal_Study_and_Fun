import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.multiclass import OneVsOneClassifier
from sklearn.metrics import accuracy_score

import warnings
warnings.filterwarnings('ignore')
#About the dataset¶
#The data set being used for this lab is the "Obesity Risk Prediction" data set publically
# available on UCI Library under the CCA 4.0 license. The data set has 17 attributes in total
# along with 2,111 samples.

#The attributes of the dataset are descibed below.
'''
Gender	Categorical
Age	Continuous
Height	Continuous
Weight	Continuous
family_history_with_overweight	Binary	Has a family member suffered or suffers from overweight?
FAVC	Binary	Do you eat high caloric food frequently?
FCVC	Integer	Do you usually eat vegetables in your meals?
NCP	Continuous	How many main meals do you have daily?
CAEC	Categorical	Do you eat any food between meals?
SMOKE	Binary	Do you smoke?
CH2O	Continuous	How much water do you drink daily?
SCC	Binary	Do you monitor the calories you eat daily?
FAF	Continuous	How often do you have physical activity?
TUE	Integer	How much time do you use technological devices such as cell phone, videogames, television, computer and others?
CALC	Categorical	How often do you drink alcohol?
MTRANS	Categorical	Which transportation do you usually use?
NObeyesdad	Categorical	Obesity level
'''

file_path = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/GkDzb7bWrtvGXdPOfk6CIg/Obesity-level-prediction-dataset.csv"
data= pd.read_csv(file_path)
print(data.head())

#Exploratory data analysis
#Visualize the distribution of the target var to understand class balance

#Districution of target variable
sns.countplot(y='NObeyesdad', data=data)
plt.title('Distribution of Obesity Levels')
plt.show()

#check for null values display a summary of the dataset
#   (use .info() and .describe() methods)
#check for null values
print(data.isnull().sum())
#Dataset summary
print(data.info())
print(data.describe())

#expected output
#counts of null values for each column (likely 0 for this dataset)
#dataset info including column names, data types and memory usage
#descriptinve stats for numerical columns

#Preprocessing the data
#feature scaling
# Scale the numerical features to standardize their ranges for better model performance

# Standardizing continuous numerical features
continuous_columns = data.select_dtypes(include=['float64']).columns.tolist()
scaler = StandardScaler()
scaled_features = scaler.fit_transform(data[continuous_columns])
# Converting to a DataFrame
scaled_df = pd.DataFrame(scaled_features, columns=scaler.get_feature_names_out(continuous_columns))
# Combining with the original dataset
scaled_data = pd.concat([data.drop(columns=continuous_columns), scaled_df], axis=1)
#Standardization of data is important to better define the decision
# boundaries between classes by making sure that the feature variations
# are in similar scales. The data is now ready to be used for training and testing.


#One-hot encoding
#Convert categorical variables into numerical format using one-hot encoding.
# Identifying categorical columns
categorical_columns = scaled_data.select_dtypes(include=['object']).columns.tolist()
categorical_columns.remove('NObeyesdad')  # Exclude target column
# Applying one-hot encoding
encoder = OneHotEncoder(sparse_output=False, drop='first')
encoded_features = encoder.fit_transform(scaled_data[categorical_columns])
# Converting to a DataFrame
encoded_df = pd.DataFrame(encoded_features, columns=encoder.get_feature_names_out(categorical_columns))
# Combining with the original dataset
prepped_data = pd.concat([scaled_data.drop(columns=categorical_columns), encoded_df], axis=1)
#You will observe that all the categorical variables have now been modified
# to one-hot encoded features. This increases the overall number of fields
# to 24.


# Encoding the target variable
prepped_data['NObeyesdad'] = prepped_data['NObeyesdad'].astype('category').cat.codes
prepped_data.head()

#Separate the input and target data
# Preparing final dataset
X = prepped_data.drop('NObeyesdad', axis=1)
y = prepped_data['NObeyesdad']

#Split the data into training and testing subsets.
# Splitting data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

'''
Logistic Regression with One-vs-All
In the One-vs-All approach:

Advantages:
Simpler and more efficient in terms of the number of classifiers (k)
Easier to implement for algorithms that naturally provide confidence scores (e.g., logistic regression, SVM).
Disadvantages:
Classifiers may struggle with class imbalance since each binary classifier must distinguish between one class and the rest.
Requires the classifier to perform well even with highly imbalanced datasets, as the "all" group typically contains more samples than the "one" class.The algorithm trains a single binary classifier for each class.
Each classifier learns to distinguish a single class from all the others combined.
If there are k classes, k classifiers are trained.
During prediction, the algorithm evaluates all classifiers on each input, and selects the class with the highest confidence score as the predicted class.
Advantages:
Simpler and more efficient in terms of the number of classifiers (k)
Easier to implement for algorithms that naturally provide confidence scores (e.g., logistic regression, SVM).
Disadvantages:
Classifiers may struggle with class imbalance since each binary classifier must distinguish between one class and the rest.
Requires the classifier to perform well even with highly imbalanced datasets, as the "all" group typically contains more samples than the "one" class.
'''
#Train a logistic regression model using the One-vs-All strategy and
# evaluate its performance.
# Training logistic regression model using One-vs-All (default)
model_ova = LogisticRegression(multi_class='ovr', max_iter=1000)
model_ova.fit(X_train, y_train)

#You can now evaluate the accuracy of the trained model as a measure of
# its performance on unseen testing data.
# Predictions
y_pred_ova = model_ova.predict(X_test)

# Evaluation metrics for OvA
print("One-vs-All (OvA) Strategy")
print(f"Accuracy: {np.round(100*accuracy_score(y_test, y_pred_ova),2)}%")

'''
Logistic Regression with OvO
In the One-vs-One approach:

The algorithm trains a binary classifier for every pair of classes in the dataset.
If there are k classes, this results in 
 classifiers.
Each classifier is trained to distinguish between two specific classes, ignoring the rest.
During prediction, all classifiers are used, and a "voting" mechanism decides the final class by selecting the class that wins the majority of pairwise comparisons.
Advantages:
Suitable for algorithms that are computationally expensive to train on many samples because each binary classifier deals with a smaller dataset (only samples from two classes).
Can be more accurate in some cases since classifiers focus on distinguishing between two specific classes at a time.
Disadvantages:
Computationally expensive for datasets with a large number of classes due to the large number of classifiers required.
May lead to ambiguous predictions if voting results in a tie.
'''

#Train a logistic regression model using the One-vs-One (OvO) strategy
# and evaluate its performance.
# Training logistic regression model using One-vs-One
model_ovo = OneVsOneClassifier(LogisticRegression(max_iter=1000))
model_ovo.fit(X_train, y_train)

#Evaluate the accuracy of the trained model as a measure of its
# performance on unseen testing data.
# Predictions
y_pred_ovo = model_ovo.predict(X_test)

# Evaluation metrics for OvO
print("One-vs-One (OvO) Strategy")
print(f"Accuracy: {np.round(100*accuracy_score(y_test, y_pred_ovo),2)}%")

#Exercise 1
#Q1. Experiment with different test sizes in the train_test_split
#  method (e.g., 0.1, 0.3) and observe the impact on model performance.
for test_size in [0.1, 0.3]:
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=42, stratify=y)
    model_ova.fit(X_train, y_train)
    y_pred = model_ova.predict(X_test)
    print(f"Test Size: {test_size}")
    print("Accuracy:", accuracy_score(y_test, y_pred))

#Q2. Plot a bar chart of feature importance using the coefficients from
# the One vs All logistic regression model. Also try for the One vs One model.
# Feature importance
feature_importance = np.mean(np.abs(model_ova.coef_), axis=0)
plt.barh(X.columns, feature_importance)
plt.title("Feature Importance")
plt.xlabel("Importance")
plt.show()


'''Q3. Write a function obesity_risk_pipeline to automate the entire pipeline:

Loading and preprocessing the data
Training the model
Evaluating the model
The function should accept the file path and test set size as the input arguments.'''


def obesity_risk_pipeline(data_path, test_size=0.2):
    # Load data
    data = pd.read_csv(data_path)

    # Standardizing continuous numerical features
    continuous_columns = data.select_dtypes(include=['float64']).columns.tolist()
    scaler = StandardScaler()
    scaled_features = scaler.fit_transform(data[continuous_columns])

    # Converting to a DataFrame
    scaled_df = pd.DataFrame(scaled_features, columns=scaler.get_feature_names_out(continuous_columns))

    # Combining with the original dataset
    scaled_data = pd.concat([data.drop(columns=continuous_columns), scaled_df], axis=1)

    # Identifying categorical columns
    categorical_columns = scaled_data.select_dtypes(include=['object']).columns.tolist()
    categorical_columns.remove('NObeyesdad')  # Exclude target column

    # Applying one-hot encoding
    encoder = OneHotEncoder(sparse_output=False, drop='first')
    encoded_features = encoder.fit_transform(scaled_data[categorical_columns])

    # Converting to a DataFrame
    encoded_df = pd.DataFrame(encoded_features, columns=encoder.get_feature_names_out(categorical_columns))

    # Combining with the original dataset
    prepped_data = pd.concat([scaled_data.drop(columns=categorical_columns), encoded_df], axis=1)

    # Encoding the target variable
    prepped_data['NObeyesdad'] = prepped_data['NObeyesdad'].astype('category').cat.codes

    # Preparing final dataset
    X = prepped_data.drop('NObeyesdad', axis=1)
    y = prepped_data['NObeyesdad']

    # Splitting data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=42, stratify=y)

    # Training and evaluation
    model = LogisticRegression(multi_class='multinomial', max_iter=1000)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    print("Accuracy:", accuracy_score(y_test, y_pred))