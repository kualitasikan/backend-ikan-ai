import h5py
import json

with h5py.File("models/model_ikan.h5", "r") as f:
    config = f.attrs.get("model_config")

    if isinstance(config, bytes):
        config = config.decode("utf-8")

    data = json.loads(config)

    print("Model Name:", data.get("class_name"))
    print("First Layer:", data["config"]["layers"][0]["class_name"])