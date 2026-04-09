import pickle
import pandas as pd

with open ('model/model.pkl','rb') as f:
    models = pickle.load(f)
# print(models.keys())
# print(models['Economic'])
#print(models['Economic']['target'].name) 

def predict_data(model_name:str,user_input:dict):
        input_data = pd.DataFrame([user_input])
        model = models[model_name]['model']
        prediction = model.predict(input_data)
        target = models[model_name]['target']

        if isinstance(target,pd.Series):
            target_name = [target.name]
        else:
            target_name = target
        if hasattr(prediction,'tolist'):
            values = prediction.tolist()

            if isinstance(values[0],list):
                values = values[0]
            if len(target_name) == 1:
                return {target_name[0]: float(values[0])}
            return dict(zip(target, values))
        return prediction

