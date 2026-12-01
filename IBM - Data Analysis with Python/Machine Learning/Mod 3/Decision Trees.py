import numpy as np
import pandas as pd
from matplotlib import pyplot as plt
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn import metrics
#matplotlib inline
import warnings
warnings.filterwarnings('ignore')

'''
About the dataset
Imagine that you are a medical researcher compiling data for a study.
 You have collected data about a set of patients, all of whom suffered 
 from the same illness. During their course of treatment, each patient 
 responded to one of 5 medications, Drug A, Drug B, Drug C, Drug X and 
 Drug Y.

Part of your job is to build a model to find out which drug might be 
appropriate for a future patient with the same illness. The features of 
this dataset are the Age, Sex, Blood Pressure, and Cholesterol of the 
patients, and the target is the drug that each patient responded to.

It is a sample of a multiclass classifier, and you can use the training 
part of the dataset to build a decision tree, and then use it to predict 
the class of an unknown patient or to prescribe a drug to a new patient.'''

#Downloading the Data
path= 'https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-ML0101EN-SkillsNetwork/labs/Module%203/data/drug200.csv'
my_data = pd.read_csv(path)
my_data

#Data Analysis and pre-processing
my_data.info()

#This tells us that 4 out of the 6 features of this dataset are categorical
# , which will have to be converted into numerical ones to be used for
# modeling. For this, we can make use of LabelEncoder from the Scikit-Learn
# library.
label_encoder = LabelEncoder()
my_data['Sex'] = label_encoder.fit_transform(my_data['Sex'])
my_data['BP'] = label_encoder.fit_transform(my_data['BP'])
my_data['Cholesterol'] = label_encoder.fit_transform(my_data['Cholesterol'])
my_data

#check for missing values
my_data.isnull().sum()

#To evaluate the correlation of the target variable with the input
# features, it will be convenient to map the different drugs to a numerical
# value. Execute the following cell to achieve the same.
custom_map = {'drugA':0,'drugB':1,'drugC':2,'drugX':3,'drugY':4}
my_data['Drug_num'] = my_data['Drug'].map(custom_map)
my_data

#You can now use the corr() function to find the correlation of the input
# variables with the target variable.
my_data.drop('Drug',axis=1).corr()['Drug_num']
#This shows that the drug recommendation is mostly correlated with the
# Na_to_K and BP features.

#We can also understand the distribution of the dataset by plotting the
# count of the records with each drug recommendation.
category_counts = my_data['Drug'].value_counts()
# Plot the count plot
plt.bar(category_counts.index, category_counts.values, color='blue')
plt.xlabel('Drug')
plt.ylabel('Count')
plt.title('Category Distribution')
plt.xticks(rotation=45)  # Rotate labels for better readability if needed
plt.show()
#This shows us the distribution of the different classes, clearly
# indicating that Drug X and Drug Y have many more records in comparison
# to the other 3.

#For modeling this dataset with a Decision tree classifier, we first
# split the dataset into training and testing subsets. For this, we
# separate the target variable from the input variables.
y = my_data['Drug']
X = my_data.drop(['Drug','Drug_num'], axis=1)

#Now, use the train_test_split() function to separate the training data
# from the testing data. We can make use of 30% of the data for testing
# and the rest for training the Decision tree.
X_trainset, X_testset, y_trainset, y_testset = train_test_split(X, y, test_size=0.3, random_state=32)

#You can now define the Decision tree classifier as drugTree and train
# it with the training data
drugTree = DecisionTreeClassifier(criterion="entropy", max_depth = 4)
drugTree.fit(X_trainset,y_trainset)

#Now that you have trained the decision tree, we can use it to generate
# the predictions on the test set.
tree_predictions = drugTree.predict(X_testset)

#We can now check the accuracy of our model by using the accuracy metric.
print("Decision Trees's Accuracy: ", metrics.accuracy_score(y_testset, tree_predictions))

#Visualize the tree
#To understand the classification criteria derived by the Decision Tree,
# we may generate the tree plot.
plot_tree(drugTree)
plt.show()

drugTree = DecisionTreeClassifier(criterion="entropy", max_depth = 3)
drugTree.fit(X_trainset,y_trainset)
tree_predictions = drugTree.predict(X_testset)
print("Decision Trees's Accuracy: ", metrics.accuracy_score(y_testset, tree_predictions))

