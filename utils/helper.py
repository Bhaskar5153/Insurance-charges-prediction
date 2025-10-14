import sys
import os
import pickle

def save_model(model, filepath="model.pkl"):
    root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    artifacts_dir = os.path.join(root_dir, "artifacts")
    os.makedirs(artifacts_dir, exist_ok=True)
    file_path = os.path.join(artifacts_dir, filepath)

    with open(file_path, mode='wb') as file:
        pickle.dump(model, file)

    return f"Mode has been saved to {file_path} successfully."