import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pickle

data = pd.read_csv("smart_library_data.csv")

X = data.drop(["user_id","user_satisfaction"], axis=1)
y = data["user_satisfaction"]

X_train,X_test,y_train,y_test=train_test_split(
    X,y,test_size=0.2,random_state=42
)

model=RandomForestClassifier()

model.fit(X_train,y_train)

accuracy = model.score(X_test,y_test)
print("Accuracy:", accuracy, flush=True)

pickle.dump(model,open("model.pkl","wb"))
print("Model saved successfully!", flush=True)