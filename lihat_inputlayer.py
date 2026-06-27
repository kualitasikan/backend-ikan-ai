import h5py
import json

with h5py.File("models/model_ikan.h5", "r") as f:
    config = f.attrs["model_config"]

    if isinstance(config, bytes):
        config = config.decode("utf-8")

    model = json.loads(config)

    for layer in model["config"]["layers"]:
        if layer["class_name"] == "InputLayer":
            print(json.dumps(layer, indent=2))
            break