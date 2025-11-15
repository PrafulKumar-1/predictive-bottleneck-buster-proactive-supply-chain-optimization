import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
import matplotlib.pyplot as plt
import seaborn as sns

# Generate synthetic logistics data
data = {
    'ShipmentID': range(1, 101),
    'Origin': np.random.choice(['A', 'B', 'C'], 100),
    'Destination': np.random.choice(['X', 'Y', 'Z'], 100),
    'Weight': np.random.randint(10, 100, 100),
    'Distance': np.random.randint(100, 1000, 100),
    'ShippingTime': np.random.randint(1, 10, 100),
    'Cost': np.random.randint(50, 500, 100),
    'Delays': np.random.randint(0, 5, 100),
    'Priority': np.random.choice(['High', 'Medium', 'Low'], 100),
    'Bottleneck': np.random.choice([0, 1], 100, p=[0.8, 0.2]) # 0: No Bottleneck, 1: Bottleneck
}

df = pd.DataFrame(data)

# Feature Engineering
df['CostPerWeight'] = df['Cost'] / df['Weight']
df['Speed'] = df['Distance'] / df['ShippingTime']

# Convert categorical features to numerical using one-hot encoding
df = pd.get_dummies(df, columns=['Origin', 'Destination', 'Priority'], drop_first=True)

# Prepare data for the model
X = df.drop(['ShipmentID', 'Bottleneck'], axis=1)
y = df['Bottleneck']

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Train a Random Forest Classifier model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Make predictions on the test set
y_pred = model.predict(X_test)

# Evaluate the model
print("Classification Report:\n", classification_report(y_test, y_pred))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

# Feature Importance Analysis
feature_importances = model.feature_importances_
feature_names = X.columns
importance_df = pd.DataFrame({'Feature': feature_names, 'Importance': feature_importances})
importance_df = importance_df.sort_values('Importance', ascending=False)

print("\nFeature Importances:\n", importance_df)

# Visualize Feature Importances
plt.figure(figsize=(10, 6))
sns.barplot(x='Importance', y='Feature', data=importance_df)
plt.title('Feature Importances')
plt.show()

# Simulate a new shipment and predict potential bottleneck
new_shipment = {
    'Weight': 75,
    'Distance': 600,
    'ShippingTime': 5,
    'Cost': 300,
    'Delays': 1,
    'CostPerWeight': 300/75,
    'Speed': 600/5,
    'Origin_B': 0,
    'Origin_C': 1,
    'Destination_Y': 0,
    'Destination_Z': 1,
    'Priority_Low': 0,
    'Priority_Medium': 1
}

new_shipment_df = pd.DataFrame([new_shipment])

# Ensure the new shipment DataFrame has the same columns as the training data
missing_cols = set(X_train.columns) - set(new_shipment_df.columns)
for c in missing_cols:
    new_shipment_df[c] = 0
new_shipment_df = new_shipment_df[X_train.columns]

prediction = model.predict(new_shipment_df)

if prediction[0] == 1:
    print("\nPredicted: Potential Bottleneck Detected for the new shipment.")
    # Suggest preemptive solutions based on feature importances
    print("Recommendation: Consider optimizing shipping routes or increasing resources to mitigate potential delays.")
else:
    print("\nPredicted: No Bottleneck Detected for the new shipment.")